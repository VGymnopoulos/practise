import pytest
import os
import json

from exec_valid.tests.utils.ndjson_reader import NDJSONReader

VALID_CONTENT_SIMPLE = """{"payload":{"test_id":"TC-1042","test_name":"Login test","status":"passed","duration_seconds":2.43,"environment":"staging","tester":"automation"}}\n"""

VALID_CONTENT_MULTI = """{"payload":{"test_id":"TC-1042","test_name":"Login test","status":"passed","duration_seconds":2.43,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1043","test_name":"Logout test","status":"passed","duration_seconds":1.82,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1044","test_name":"Invalid login test","status":"failed","duration_seconds":3.15,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1045","test_name":"Password reset test","status":"passed","duration_seconds":4.67,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1046","test_name":"Session timeout test","status":"passed","duration_seconds":5.21,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1047","test_name":"Registration test","status":"failed","duration_seconds":6.34,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1048","test_name":"Profile update test","status":"passed","duration_seconds":2.91,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1049","test_name":"Two-factor authentication test","status":"passed","duration_seconds":7.12,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1050","test_name":"Remember me test","status":"passed","duration_seconds":2.56,"environment":"staging","tester":"automation"}}\n
{"payload":{"test_id":"TC-1051","test_name":"Account lockout test","status":"failed","duration_seconds":8.43,"environment":"staging","tester":"automation"}}\n"""

VALID_CONTENT_BLANK = """{"payload":{"test_id":"TC-1042","test_name":"Login test","status":"passed","duration_seconds":2.43,"environment":"staging","tester":"automation"}}\n
\n
{"payload":{"test_id":"TC-1051","test_name":"Account lockout test","status":"failed","duration_seconds":8.43,"environment":"staging","tester":"automation"}}\n"""

EMPTY = """"""
MALFORMED = """{"payload""TC-1042","test_name":"Login test","status":"passed","duration_seconds":,"environment""staging","tester":"automation"}"""

MALFORMED_LINE_2 = """{"payload":{"test_id":"TC-1043","test_name":"Logout test","status":"passed","duration_seconds":1.82,"environment":"staging","tester":"automation"}}\n
{"payload""TC-1042","test_name":"Login test","status":"passed","duration_seconds":,"environment":"staging","tester":"automation"}}"""



@pytest.mark.parametrize(
    "content, expected",
    [
        pytest.param(
            VALID_CONTENT_SIMPLE,
            1,
            id = "valid_ndjson_simple"
        ),
        pytest.param(
            VALID_CONTENT_MULTI,
            10,
            id = "valid_ndjson_multi_lines"
        ),
        pytest.param(
            VALID_CONTENT_BLANK,
            2,
            id = "valid_ndjson_blank_lines"
        ),
        pytest.param(
            EMPTY,
            0,
            id = "empty_ndjson"
        ),


    ]
)
def test_ndjson_reader_positive(tmp_path, content, expected):
    p = tmp_path / "tmp.ndjson"
    p.write_text(content, encoding="utf-8")

    data = list(NDJSONReader.parse_test_data(p))
    assert len(data) == expected

@pytest.mark.parametrize(
    "content, line",
    [
        pytest.param(
            MALFORMED,
            1,
            id = "malformed_ndjson_exception"
        ),

        pytest.param(
            MALFORMED_LINE_2,
            3,
            id = "malformed_ndjson_exception_correct_line"
        )

    ]
)
def test_ndjson_reader_negative(tmp_path, content, line, caplog):
    p = tmp_path / "tmp.ndjson"
    p.write_text(content, encoding="utf-8")
    
    with pytest.raises(json.JSONDecodeError) as e:
        data = list(NDJSONReader.parse_test_data(p))

    assert f"line {line}" in caplog.text       
