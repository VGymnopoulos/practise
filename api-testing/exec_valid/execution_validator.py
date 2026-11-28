VALID_STATUSES = {"passed", "failed", "skipped"}
VALID_ENVIRONMENTS = {"dev", "staging", "production"}


def validate_execution(payload: dict) -> bool:

    if not isinstance(payload, dict):
        return False

    required_fields = [
        "test_id",
        "test_name",
        "status",
        "duration_seconds",
        "environment",
        "tester",
    ]

    if any(field not in payload for field in required_fields):
        return False

    if not isinstance(payload["test_id"], str) or not payload["test_id"].strip():
        return False

    if not isinstance(payload["test_name"], str) or not payload["test_name"].strip():
        return False

    if payload["status"] not in VALID_STATUSES:
        return False

    duration = payload["duration_seconds"]

    if isinstance(duration, bool) or not isinstance(duration, (int, float)):
        return False

    if duration < 0:
        return False

    if payload["environment"] not in VALID_ENVIRONMENTS:
        return False

    if not isinstance(payload["tester"], str) or not payload["tester"].strip():
        return False

    return True