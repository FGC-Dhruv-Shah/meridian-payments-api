"""Audit logging helpers for payment and authentication events."""

import logging

logger = logging.getLogger("meridian.audit")


def log_payment_event(payload):
    """Record a processed payment on the audit trail."""
    logger.info(
        "Payment processed: card=%s cvv=%s token=%s amount=%s %s",
        payload.get("card_number"),
        payload.get("cvv"),
        payload.get("token"),
        payload.get("amount"),
        payload.get("currency"),
    )


def record_auth_attempt(username, success):
    """Record the outcome of an authentication attempt."""
    if success:
        logger.info("Authentication succeeded for user '%s'", username)
