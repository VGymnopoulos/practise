import json
import logging

class NDJSONReader:

    @staticmethod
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