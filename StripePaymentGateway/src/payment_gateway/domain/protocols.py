"""Domain Protocols (structural typing) and Context Managers."""

from types import TracebackType
from typing import Protocol, runtime_checkable

from payment_gateway.domain.exceptions import IdempotencyConflictError
from payment_gateway.domain.models import Money, PaymentIntentRecord, WebhookEvent


@runtime_checkable
class PaymentGateway(Protocol):
    """Structural interface that both FakeStripeGateway and StripeSDKGateway implement."""

    def create_intent(
        self,
        *,
        customer_id: str,
        money: Money,
        idempotency_key: str,
        metadata: dict[str, str] | None = None,
    ) -> PaymentIntentRecord: ...

    def confirm_intent(
        self,
        intent_id: str,
        *,
        payment_method: str,
    ) -> PaymentIntentRecord: ...

    def refund_intent(
        self,
        intent_id: str,
        *,
        amount_minor: int | None = None,
    ) -> PaymentIntentRecord: ...

    def verify_webhook(self, raw_payload: bytes, signature_header: str) -> WebhookEvent: ...


class IdempotencyLock:
    """Context manager ensuring in-flight idempotency keys are always released on exit."""

    def __init__(self, active_keys: set[str], key: str) -> None:
        self._active_keys = active_keys
        self._key = key
        self._acquired = False

    def __enter__(self) -> "IdempotencyLock":
        if self._key in self._active_keys:
            raise IdempotencyConflictError(
                f"Request with Idempotency-Key '{self._key}' is already in progress"
            )
        self._active_keys.add(self._key)
        self._acquired = True
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        if self._acquired:
            self._active_keys.discard(self._key)
            self._acquired = False
        # Never suppress exceptions inside a payment block; let callers handle/log them.
        return False
