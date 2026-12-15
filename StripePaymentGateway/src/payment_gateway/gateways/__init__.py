"""Payment gateway provider implementations."""

from payment_gateway.gateways.fake_stripe import FakeStripeGateway

__all__ = ["FakeStripeGateway"]
