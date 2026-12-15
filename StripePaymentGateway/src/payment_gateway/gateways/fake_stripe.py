"""Local in-memory Stripe PaymentGateway simulator (works offline and in CI)."""

import hashlib
import hmac
import json
import uuid

from payment_gateway.domain.exceptions import (
    CardDeclinedError,
    IdempotencyConflictError,
    InvalidMoneyError,
    PaymentError,
    WebhookSignatureError,
)
from payment_gateway.domain.models import (
    Money,
    PaymentIntentRecord,
    PaymentStatus,
    WebhookEvent,
)
from payment_gateway.domain.protocols import IdempotencyLock


class FakeStripeGateway:
    """In-memory Stripe simulator implementing the PaymentGateway Protocol."""

    def __init__(self, webhook_secret: str = "whsec_local_test_secret") -> None:
        self._webhook_secret = webhook_secret
        self._intents: dict[str, PaymentIntentRecord] = {}
        self._idempotency_store: dict[str, tuple[str, PaymentIntentRecord]] = {}
        self._active_locks: set[str] = set()

    @staticmethod
    def _fingerprint(customer_id: str, money: Money, metadata: dict[str, str]) -> str:
        canonical = json.dumps(
            {
                "customer_id": customer_id,
                "amount_minor": money.amount_minor,
                "currency": money.currency.value,
                "metadata": metadata,
            },
            sort_keys=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def create_intent(
        self,
        *,
        customer_id: str,
        money: Money,
        idempotency_key: str,
        metadata: dict[str, str] | None = None,
    ) -> PaymentIntentRecord:
        if not idempotency_key.strip():
            raise IdempotencyConflictError("Idempotency-Key must not be empty")

        meta = dict(metadata or {})
        request_hash = self._fingerprint(customer_id, money, meta)

        with IdempotencyLock(self._active_locks, idempotency_key):
            if existing := self._idempotency_store.get(idempotency_key):
                stored_hash, stored_intent = existing
                if stored_hash != request_hash:
                    raise IdempotencyConflictError(
                        f"Idempotency-Key '{idempotency_key}' was already used with a different payload"
                    )
                return stored_intent

            intent = PaymentIntentRecord(
                intent_id=f"pi_fake_{uuid.uuid4().hex[:12]}",
                customer_id=customer_id,
                money=money,
                idempotency_key=idempotency_key,
                metadata=meta,
            )
            self._intents[intent.intent_id] = intent
            self._idempotency_store[idempotency_key] = (request_hash, intent)
            return intent

    def confirm_intent(
        self,
        intent_id: str,
        *,
        payment_method: str,
    ) -> PaymentIntentRecord:
        intent = self._get_intent(intent_id)

        match payment_method:
            case "pm_card_declined":
                raise CardDeclinedError("Insufficient funds", decline_code="insufficient_funds")
            case "pm_card_fraud":
                raise CardDeclinedError("Suspected fraud", decline_code="fraudulent")
            case pm if pm.startswith("pm_"):
                intent.transition_to(PaymentStatus.SUCCEEDED)
                return intent
            case _:
                raise PaymentError(f"Unsupported payment_method: {payment_method}", code="invalid_pm")

    def refund_intent(
        self,
        intent_id: str,
        *,
        amount_minor: int | None = None,
    ) -> PaymentIntentRecord:
        intent = self._get_intent(intent_id)
        if amount_minor is not None and amount_minor <= 0:
            raise InvalidMoneyError("Refund amount must be positive")
        if amount_minor is not None and amount_minor > intent.refundable_minor:
            raise InvalidMoneyError(
                f"Refund {amount_minor} exceeds refundable balance {intent.refundable_minor}"
            )
        intent.transition_to(PaymentStatus.REFUNDED)
        return intent

    def sign_webhook_payload(self, raw_payload: bytes, timestamp: int = 1_700_000_000) -> str:
        """Helper for local testing: produces a Stripe-compatible 't=...,v1=...' header."""
        signed_payload = f"{timestamp}.".encode("utf-8") + raw_payload
        signature = hmac.new(
            self._webhook_secret.encode("utf-8"),
            signed_payload,
            hashlib.sha256,
        ).hexdigest()
        return f"t={timestamp},v1={signature}"

    def verify_webhook(self, raw_payload: bytes, signature_header: str) -> WebhookEvent:
        parts = dict(item.split("=", 1) for item in signature_header.split(",") if "=" in item)
        timestamp = parts.get("t")
        received_sig = parts.get("v1")
        if not timestamp or not received_sig:
            raise WebhookSignatureError("Malformed Stripe-Signature header")

        signed_payload = f"{timestamp}.".encode("utf-8") + raw_payload
        expected_sig = hmac.new(
            self._webhook_secret.encode("utf-8"),
            signed_payload,
            hashlib.sha256,
        ).hexdigest()

        if not hmac.compare_digest(expected_sig, received_sig):
            raise WebhookSignatureError("Webhook HMAC signature mismatch")

        data = json.loads(raw_payload.decode("utf-8"))
        return WebhookEvent(
            event_id=str(data["id"]),
            event_type=str(data["type"]),
            intent_id=str(data["data"]["object"]["id"]),
            payload=data,
        )

    def _get_intent(self, intent_id: str) -> PaymentIntentRecord:
        if (intent := self._intents.get(intent_id)) is None:
            raise PaymentError(f"PaymentIntent '{intent_id}' not found", code="resource_missing")
        return intent
