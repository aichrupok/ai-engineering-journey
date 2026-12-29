from classifier import classify, parse_label
import json
from anthropic import Anthropic
from dotenv import load_dotenv
import os
import logging

load_dotenv()

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

if __name__ == "__main__":
    responses = [{"label": "negative"}, {"label": "positive"}, [], {"sentiment": "neutral"}, {"label": "nuetral"}]
    expected_labels = ["positive", "positive", None, None, None]

    for response, expected_label in zip(responses, expected_labels):
        res_str: str = json.dumps(response)
        actual_label = parse_label(res_str)
        print(f"response: {response}, expected_label: {expected_label}, and actual_label: {actual_label}")
        assert expected_label == actual_label, f"{expected_label} and {actual_label} not matched."
        

    label = classify(client, "Global chipmaker raises full-year revenue forecast on strong AI server demand")
    print("label::::", label)