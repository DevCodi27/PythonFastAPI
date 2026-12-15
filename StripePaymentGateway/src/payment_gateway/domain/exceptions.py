"""Domain exceptions for the Stripe Payment Gateway."""


class PaymentError(Exception):
    """Base exception for all payment gateway domain errors."""

    def __init__(self, message: str, *, code: str = "payment_error") -> None:
        super().__init__(message)
        self.message = message
        self.code = code


class InvalidMoneyError(PaymentError):
    """Raised when a monetary amount or currency format is invalid."""

    def __init__(self, message: str) -> None:
        super().__init__(message, code="invalid_money")


class CurrencyMismatchError(PaymentError):
    """Raised when combining Money values of different currencies."""

    def __init__(self, expected: str, actual: str) -> None:
        super().__init__(
            f"Currency mismatch: expected {expected}, got {actual}",
            code="currency_mismatch",
        )


class InvalidStateTransitionError(PaymentError):
    """Raised when a payment intent attempts an illegal lifecycle transition."""

    def __init__(self, current: str, target: str) -> None:
        super().__init__(
            f"Cannot transition payment from '{current}' to '{target}'",
            code="invalid_state_transition",
        )


class CardDeclinedError(PaymentError):
    """Raised when the payment provider declines a card charge."""

    def __init__(self, reason: str, *, decline_code: str = "generic_decline") -> None:
        super().__init__(f"Card declined: {reason}", code=decline_code)
        self.decline_code = decline_code


class IdempotencyConflictError(PaymentError):
    """Raised when an Idempotency-Key is reused with a different request payload or while locked."""

    def __init__(self, message: str) -> None:
        super().__init__(message, code="idempotency_conflict")


class WebhookSignatureError(PaymentError):
    """Raised when Stripe webhook HMAC signature verification fails."""

    def __init__(self, message: str = "Invalid Stripe webhook signature") -> None:
        super().__init__(message, code="invalid_webhook_signature")
