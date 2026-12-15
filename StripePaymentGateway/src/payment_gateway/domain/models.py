"""Core payment domain value objects, entities, and state machine."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from enum import StrEnum

from payment_gateway.domain.exceptions import (
    CurrencyMismatchError,
    InvalidMoneyError,
    InvalidStateTransitionError,
)


class Currency(StrEnum):
    """Supported ISO-4217 currencies (lowercase to match Stripe's API convention)."""

    USD = "usd"
    EUR = "eur"
    GBP = "gbp"
    INR = "inr"
    JPY = "jpy"


# O(1) membership lookup for zero-decimal currencies (Stripe has no cents for JPY).
ZERO_DECIMAL_CURRENCIES: frozenset[Currency] = frozenset({Currency.JPY})


class PaymentStatus(StrEnum):
    """Lifecycle states modeled after Stripe PaymentIntent statuses."""

    REQUIRES_PAYMENT_METHOD = "requires_payment_method"
    REQUIRES_CONFIRMATION = "requires_confirmation"
    PROCESSING = "processing"
    SUCCEEDED = "succeeded"
    CANCELED = "canceled"
    REFUNDED = "refunded"


# Finite-state machine transition table (data-driven instead of nested if/elif chains).
ALLOWED_TRANSITIONS: dict[PaymentStatus, frozenset[PaymentStatus]] = {
    PaymentStatus.REQUIRES_PAYMENT_METHOD: frozenset(
        {PaymentStatus.REQUIRES_CONFIRMATION, PaymentStatus.CANCELED}
    ),
    PaymentStatus.REQUIRES_CONFIRMATION: frozenset(
        {PaymentStatus.PROCESSING, PaymentStatus.SUCCEEDED, PaymentStatus.CANCELED}
    ),
    PaymentStatus.PROCESSING: frozenset(
        {PaymentStatus.SUCCEEDED, PaymentStatus.REQUIRES_PAYMENT_METHOD, PaymentStatus.CANCELED}
    ),
    PaymentStatus.SUCCEEDED: frozenset({PaymentStatus.REFUNDED}),
    PaymentStatus.CANCELED: frozenset(),
    PaymentStatus.REFUNDED: frozenset(),
}

TERMINAL_STATUSES: frozenset[PaymentStatus] = frozenset(
    {PaymentStatus.CANCELED, PaymentStatus.REFUNDED}
)


@dataclass(frozen=True, slots=True)
class Money:
    """Immutable monetary value stored in integer minor units (e.g. cents) to avoid float drift."""

    amount_minor: int
    currency: Currency = Currency.USD

    def __post_init__(self) -> None:
        if isinstance(self.amount_minor, bool) or not isinstance(self.amount_minor, int):
            raise InvalidMoneyError("amount_minor must be an exact integer")
        if self.amount_minor < 0:
            raise InvalidMoneyError("Monetary amount cannot be negative")

    @classmethod
    def from_decimal(cls, amount: Decimal | str, currency: Currency = Currency.USD) -> "Money":
        """Construct Money from an exact Decimal or numeric string (never pass raw float)."""
        try:
            dec = amount if isinstance(amount, Decimal) else Decimal(amount)
        except (InvalidOperation, TypeError) as err:
            raise InvalidMoneyError(f"Invalid decimal amount: {amount!r}") from err

        if not dec.is_finite() or dec < 0:
            raise InvalidMoneyError(f"Amount must be finite and non-negative: {dec}")

        factor = Decimal("1") if currency in ZERO_DECIMAL_CURRENCIES else Decimal("100")
        minor = int((dec * factor).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
        return cls(amount_minor=minor, currency=currency)

    def to_decimal(self) -> Decimal:
        """Convert minor units back to major currency units as an exact Decimal."""
        if self.currency in ZERO_DECIMAL_CURRENCIES:
            return Decimal(self.amount_minor)
        return (Decimal(self.amount_minor) / Decimal("100")).quantize(Decimal("0.01"))

    def _assert_same_currency(self, other: "Money") -> None:
        if self.currency != other.currency:
            raise CurrencyMismatchError(self.currency.value, other.currency.value)

    def __add__(self, other: object) -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        self._assert_same_currency(other)
        return Money(self.amount_minor + other.amount_minor, self.currency)

    def __sub__(self, other: object) -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        self._assert_same_currency(other)
        if other.amount_minor > self.amount_minor:
            raise InvalidMoneyError("Subtraction cannot produce a negative Money balance")
        return Money(self.amount_minor - other.amount_minor, self.currency)

    def __str__(self) -> str:
        return f"{self.currency.value.upper()} {self.to_decimal()}"


@dataclass(slots=True)
class PaymentIntentRecord:
    """Mutable domain entity representing a payment intent and its lifecycle."""

    intent_id: str
    customer_id: str
    money: Money
    idempotency_key: str
    status: PaymentStatus = PaymentStatus.REQUIRES_CONFIRMATION
    refunded_minor: int = 0
    metadata: dict[str, str] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    @property
    def is_terminal(self) -> bool:
        """Return True if the payment cannot transition to any other non-refund state."""
        return self.status in TERMINAL_STATUSES

    @property
    def refundable_minor(self) -> int:
        """Remaining refundable minor units if the payment succeeded."""
        if self.status != PaymentStatus.SUCCEEDED:
            return 0
        return max(0, self.money.amount_minor - self.refunded_minor)

    def transition_to(self, target: PaymentStatus) -> None:
        """Advance payment state according to the strict Stripe state machine."""
        allowed = ALLOWED_TRANSITIONS.get(self.status, frozenset())
        if target not in allowed:
            raise InvalidStateTransitionError(self.status.value, target.value)

        match target:
            case PaymentStatus.REFUNDED:
                self.refunded_minor = self.money.amount_minor
                self.status = target
            case _:
                self.status = target


@dataclass(frozen=True, slots=True)
class WebhookEvent:
    """Verified Stripe webhook event value object (hashable & immutable)."""

    event_id: str
    event_type: str
    intent_id: str
    payload: dict[str, object] = field(compare=False, hash=False)
    received_at: datetime = field(default_factory=lambda: datetime.now(UTC), compare=False, hash=False)
