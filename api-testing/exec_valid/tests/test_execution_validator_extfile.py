import json
import logging

from pathlib import Path
from exec_valid.execution_validator import validate_execution

logging.basicConfig(format='Date-Time : %(asctime)s : Line No. : %(lineno)d - %(message)s', \
                    level = logging.ERROR, datefmt='%Y-%m-%d %H:%M:%S')

TEST_DIR = Path(__file__).parent

file_path = TEST_DIR / "data/execution_test_cases.ndjson"

def parse_test_data(path_to_file):

    with open(path_to_file, mode = "r", encoding = "utf-8") as file:
        try:
            for line_num, line in enumerate (file, start = 1):
                logging.debug(line_num)
                if line.strip():
                    yield json.loads(line)
        except json.JSONDecodeError as e:
            logging.error(f"Error decoding JSON on line {line_num}: {e}")
            raise

def test(subtests):

    data = parse_test_data(file_path)
    #print(next(data))
    for test_data in data:
        with subtests.test(msg=test_data["id"], data=test_data["payload"]):
            assert validate_execution(test_data["payload"]) == test_data["expected"]

