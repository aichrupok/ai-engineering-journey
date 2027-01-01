from classifier import classify, parse_label, process_response
import json
from anthropic import Anthropic
from dotenv import load_dotenv
import os
import logging
from logging_config import setup_logging

load_dotenv()

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
setup_logging()


if __name__ == "__main__":
    responses = [
        """{"label": "positive"}""",
        "[]",
        """{"sentiment": "neutral"}""",
        """{"label": "nuetral"}""",
        """```json
{"label": "positive"}
```""","""```{"label": "positive"}```"""
    ]
    expected_labels = ["positive", None, None, None, "positive", "positive"]

    actual_labels = []

    for response, expected_label in zip(responses, expected_labels):

        actual_label = parse_label(response)
        actual_labels.append(actual_label)
        logging.info(
            f"response: {response}, expected_label: {expected_label}, and actual_label: {actual_label}"
        )
        assert (
            expected_label == actual_label
        ), f"{expected_label} and {actual_label} not matched."

    label = classify(client, "Global chipmaker raises full-year revenue forecast on strong AI server demand")
    actual_labels.append(label)
    logging.info(f"label:::: {actual_labels}")