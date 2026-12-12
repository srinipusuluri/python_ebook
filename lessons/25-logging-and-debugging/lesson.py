"""Lesson 25: Logging and Debugging."""

import logging
from time import perf_counter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s"
)

logger = logging.getLogger("crm")

def process_account(account_id):
    start = perf_counter()
    logger.info("Processing account_id=%s", account_id)
    try:
        if not account_id:
            raise ValueError("Missing account ID")
        return {"account_id": account_id, "status": "ok"}
    except Exception:
        logger.exception("Account processing failed")
        raise
    finally:
        logger.info("Elapsed seconds=%.4f", perf_counter() - start)

process_account("001-demo")
