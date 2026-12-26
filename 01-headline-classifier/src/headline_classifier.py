from dotenv import load_dotenv
import anthropic
import logging
from headline import Headline 
import json

# 1. Load the variables from the .env file into your program
load_dotenv()

# 2. Initialize the client
# It automatically looks for the "ANTHROPIC_API_KEY" environment variable
client= anthropic.Anthropic()


def classify_headline (headline: Headline | None = None) -> str: 
    # 3. Send message to Claude
    try :
        if not headline:
            logging.warning("No headline found in the classify_headline request")
            return None
        
        headline_text = headline.text
        instruction_text = "Classify this headline and please return a json message only with no explanation. The label value in the json can be positive or negative or neutral. The json format would be - {\"label\": \"positive\"}. The headline is - "

        prompt_text = instruction_text + headline_text

        logging.info(f"Prompt is - {prompt_text}")

        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt_text}]
        ) 

        predicted_label = message.content[0].text
        print("========Start=========")
        logging.info(f"predicted_label: {predicted_label}")
        print("========End=========")
        return predicted_label

    except anthropic.AuthenticationError as e:
        logging.error("Error: Invalid or missing API key. Check your ANTHROPIC_API_KEY in the .env file.")
    except anthropic.RateLimitError as e:
        logging.error("Error: Rate limit exceeded. You have sent too many requests - please wait a moment and try again.")


def classify_headlines(headlines: list[Headline] | None = None) -> list[Headline]:
    try :

        cloned_headlines = headlines.copy()

        for headline in cloned_headlines:

            try:

                predicted_label_json = classify_headline(headline)

                if not predicted_label_json or (isinstance(predicted_label_json, str) and not predicted_label_json.strip()):
                    logging.warning(f"Error: No or invalid predicted label returned for headline. headline-text: {headline.text}, predicted-label: {predicted_label_json}")
                    continue

                predicted_label_dict = json.loads(predicted_label_json)

                predicted_label = predicted_label_dict["label"]

                headline.predicted_label = predicted_label
            except json.JSONDecodeError as e:
                logging.error(f"Error: Invalid json: Headline: {headline}, predicted_label_json: {predicted_label_json}")
                # If the JSON doesn't parse, or the label is missing or isn't one of the three, leave predicted_label as None and continue.
                predicted_label = None
            except ValueError as e:
                logging.error(f"Error: Invalid value detected. Headline: {headline}, predicted_label: {predicted_label}, {e}")

    except ValueError as e:
        raise ValueError(f"Error: Invalid value. {e}")

    return cloned_headlines

def headline_classify_accuracy(headlines: list[Headline], mismatch_headlines: list[Headline]) -> int:

    headlines = [headline for headline in headlines if headline.label or (isinstance(headline.label, str) and headline.label.strip())]

    return (len(headlines) - len (mismatch_headlines)) / len(headlines)

