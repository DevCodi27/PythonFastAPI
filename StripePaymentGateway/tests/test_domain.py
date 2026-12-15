"""Module 1 & 2 verification tests for the Stripe Payment Gateway domain."""

from decimal import Decimal
import json

import pytest

from payment_gateway.domain import (
    CardDeclinedError,
    Currency,
    CurrencyMismatchError,
    IdempotencyConflictError,
    IdempotencyLock,
    InvalidMoneyError,
    InvalidStateTransitionError,
    Money,
    PaymentGateway,
    PaymentStatus,
    WebhookSignatureError,
)
from payment_gateway.gateways import FakeStripeGateway


def test_money_decimal_precision_and_arithmetic() -> None:
    item_a = Money.from_decimal("10.10", Currency.USD)
    item_b = Money.from_decimal("20.20", Currency.USD)
    total = item_a + item_b

    assert total.amount_minor == 3030
    assert total.to_decimal() == Decimal("30.30")
    assert str(total) == "USD 30.30"


def test_money_zero_decimal_currency_jpy() -> None:
    yen = Money.from_decimal("1500", Currency.JPY)
    assert yen.amount_minor == 1500
    assert yen.to_decimal() == Decimal("1500")


def test_money_rejects_currency_mismatch_and_negative_values() -> None:
    usd = Money(1000, Currency.USD)
    eur = Money(1000, Currency.EUR)

    with pytest.raises(CurrencyMismatchError):
        _ = usd + eur

    with pytest.raises(InvalidMoneyError):
        Money(-1, Currency.USD)


def test_fake_stripe_gateway_satisfies_protocol_and_lifecycle() -> None:
    gateway: PaymentGateway = FakeStripeGateway()
    assert isinstance(gateway, PaymentGateway)

    intent = gateway.create_intent(
        customer_id="cus_123",
        money=Money.from_decimal("49.99", Currency.USD),
        idempotency_key="idem-order-1001",
        metadata={"order_id": "ORD-1001"},
    )
    assert intent.status == PaymentStatus.REQUIRES_CONFIRMATION

    # Idempotent replay with same payload returns exact same intent
    replayed = gateway.create_intent(
        customer_id="cus_123",
        money=Money.from_decimal("49.99", Currency.USD),
        idempotency_key="idem-order-1001",
        metadata={"order_id": "ORD-1001"},
    )
    assert replayed.intent_id == intent.intent_id

    # Reusing key with different amount raises IdempotencyConflictError
    with pytest.raises(IdempotencyConflictError):
        gateway.create_intent(
            customer_id="cus_123",
            money=Money.from_decimal("99.99", Currency.USD),
            idempotency_key="idem-order-1001",
            metadata={"order_id": "ORD-1001"},
        )

    confirmed = gateway.confirm_intent(intent.intent_id, payment_method="pm_card_visa")
    assert confirmed.status == PaymentStatus.SUCCEEDED
    assert confirmed.refundable_minor == 4999

    refunded = gateway.refund_intent(intent.intent_id)
    assert refunded.status == PaymentStatus.REFUNDED
    assert refunded.is_terminal is True

    with pytest.raises(InvalidStateTransitionError):
        refunded.transition_to(PaymentStatus.SUCCEEDED)


def test_declined_card_and_idempotency_lock_cleanup() -> None:
    gateway = FakeStripeGateway()
    intent = gateway.create_intent(
        customer_id="cus_456",
        money=Money(2500, Currency.USD),
        idempotency_key="idem-decline-1",
    )

    with pytest.raises(CardDeclinedError) as exc_info:
        gateway.confirm_intent(intent.intent_id, payment_method="pm_card_declined")
    assert exc_info.value.code == "insufficient_funds"

    # Context manager always releases lock even when an exception occurs inside the block
    active_keys: set[str] = set()
    with pytest.raises(RuntimeError):
        with IdempotencyLock(active_keys, "lock-1"):
            assert "lock-1" in active_keys
            raise RuntimeError("boom")
    assert "lock-1" not in active_keys


def test_webhook_hmac_signature_verification() -> None:
    gateway = FakeStripeGateway(webhook_secret="whsec_test_secret")
    raw_body = json.dumps(
        {
            "id": "evt_123",
            "type": "payment_intent.succeeded",
            "data": {"object": {"id": "pi_fake_abc"}},
        }
    ).encode("utf-8")

    sig_header = gateway.sign_webhook_payload(raw_body)
    event = gateway.verify_webhook(raw_body, sig_header)
    assert event.event_id == "evt_123"
    assert event.event_type == "payment_intent.succeeded"

    with pytest.raises(WebhookSignatureError):
        gateway.verify_webhook(raw_body, "t=1700000000,v1=deadbeef")
