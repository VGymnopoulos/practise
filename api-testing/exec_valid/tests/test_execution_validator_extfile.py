import pytest
import json


def parse_test_data(path_to_file):

    with open(path_to_file, mode = "r") as file:
        return json.load(file.read())

