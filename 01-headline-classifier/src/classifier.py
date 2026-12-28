import json
from anthropic import Anthropic
import json
import logging

def parse_label(raw:str) -> str | None:
    try:
        predict_label = None
        ALLOWED_LABELS : list[str] = ["positive", "negative", "neutral"]

        if not raw or not isinstance(raw, str) or not raw.strip():
            logging.warning(f"Error. Invalid json to parse. json: {raw}")
            return predict_label
        
        response_obj = json.loads(raw)
        response_label = response_obj["label"]

        predict_label = response_label if response_label in ALLOWED_LABELS else None
    except json.JSONDecodeError as e:
        logging.warning(f"Error: JSON parse failed for the json response: {raw}")
    except TypeError as e:
        logging.warning(f"Error. Invalid request type for the json response {raw}")
    except KeyError as e:
        logging.warning(f"Error. Invalid key in response for the json response: {raw}. Response: {response_obj}")

    return predict_label

def classify(client : Anthropic, text: str) -> str | None:

    if not client or not text.strip():
        logging.warning(f"Invalid request for the headline {text} and anthropic client {client}")

    message =  client.messages.create(
        system="Classify the headline and return in JSON format only with the only valid key - \"label\" " \
        "and the valid values for the label would be positive, negative, neutral." \
        "positive - conveys praise, improvement, happiness, increase in goodness, decrease in badness"
        "negative - conveys degrowth, infamous, or sadness, opposite of any postive feeling"
        "neutral - conveys neutral facts",
        messages=[{
            "role": "user",
            "content": text
        }],
        max_tokens=1024,
        model="claude-sonnet-4-6"
    )

    return parse_label(message.content[0].text)




