import json
import logging

from pathlib import Path
from exec_valid.execution_validator import validate_execution
from exec_valid.tests.utils.ndjson_reader import NDJSONReader

logging.basicConfig(format='Date-Time : %(asctime)s : Line No. : %(lineno)d - %(message)s', \
                    level = logging.ERROR, datefmt='%Y-%m-%d %H:%M:%S')

TEST_DIR = Path(__file__).parent

file_path = TEST_DIR / "data/execution_test_cases.ndjson"

def test(subtests):

    data = NDJSONReader.parse_test_data(file_path)
    for test_data in data:
        with subtests.test(msg=test_data["id"], data=test_data["payload"]):
            assert validate_execution(test_data["payload"]) == test_data["expected"]

