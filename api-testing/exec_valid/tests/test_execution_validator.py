
import pytest

from exec_valid.execution_validator import validate_execution

def get_payload(remove = None, **overrides ):
    payload = {
        "test_id": "TC-1042",
        "test_name": "Login test",
        "status": "passed",
        "duration_seconds": 2.43,
        "environment": "staging",
        "tester": "automation",
    }

    payload.update(overrides)

    if remove:
        payload.pop(remove)

    return payload


@pytest.mark.parametrize(
    "payload, expected",
    [
        pytest.param(
            get_payload(),
            True,
            id = "valid_payload"
        ),
            pytest.param(
            get_payload(duration_seconds = 0),
            True,
            id = "valid_payload_0sec"
        ),
            pytest.param(
            get_payload(status = "skipped"),
            True,
            id = "valid_payload_status_skipped"
        ),
            pytest.param(
            get_payload(environment = "production"),
            True,
            id = "valid_payload_env_prod"
        ),
    ]
)
def test_valid_payload(payload, expected):

    result = validate_execution(payload)
    assert result == expected
    
@pytest.mark.parametrize(
    "payload, expected",
    [
            pytest.param(
            get_payload(remove = "test_id"),
            False,
            id = "invalid_payload_no_id"
        ),
            pytest.param(
            get_payload(test_name = ""),
            False,
            id = "invalid_payload_empty_name"
        ),
            pytest.param(
            get_payload(status = "Unknown"),
            False,
            id = "invalid_payload_status_unknown"
        ),
            pytest.param(
            get_payload(duration_seconds = -1),
            False,
            id = "invalid_payload_neg_dur"
        ),
            pytest.param(
            get_payload(duration_seconds = "2.5"),
            False,
            id = "invalid_payload_invalid_dur_type"
        ),
            pytest.param(
            get_payload(environment = "qa"),
            False,
            id = "invalid_payload_invalid_environment"
        ),
            pytest.param(
            get_payload(remove = "tester"),
            False,
            id = "invalid_payload_missing_tester"
        ),
            pytest.param(
            get_payload(tester = ""),
            False,
            id = "invalid_payload_empty_tester"
        ),
            pytest.param(
            get_payload(test_id = None),
            False,
            id = "invalid_payload_id_none"
        ),
            pytest.param(
            get_payload(duration_seconds = True),
            False,
            id = "invalid_payload_duration_sec_bool_value"
        ),
            pytest.param(
            get_payload(status = None),
            False,
            id = "invalid_payload_status_none"
        ),
            pytest.param(
            get_payload(tester = ""),
            False,
            id = "invalid_payload_empty_tester"
        ),
            pytest.param(
            [1, 2, 3, 4, 5],
            False,
            id = "invalid_payload_type"
        ),
    ]

)
def test_invalid_payload(payload, expected):

    result = validate_execution(payload)
    assert result == expected

