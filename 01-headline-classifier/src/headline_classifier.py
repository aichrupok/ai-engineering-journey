from dotenv import load_dotenv
import anthropic
import logging
from headline import Headline
import json

# 1. Load the variables from the .env file into your program
load_dotenv()

# 2. Initialize the client
# It automatically looks for the "ANTHROPIC_API_KEY" environment variable
client = anthropic.Anthropic()


def classify_headline(headline: Headline | None = None) -> str:
    # 3. Send message to Claude
    try:
        if not headline:
            logging.warning("No headline found in the classify_headline request")
            return None

        system_text = """You are a news headline sentiment classifier.
        Classify the user's headline into exactly one label and return ONLY valid JSON with no explanation or extra text.
        
        Required JSON format:
        {"label": "positive"}
        
        Label definitions:
        - positive: Conveys good news, growth, success, achievements, praise, or optimistic developments.
        - negative: Conveys bad news, decline, losses, failures, criticism, conflict, or pessimistic developments.
        - neutral: Purely factual, balanced, routine announcements, or ambiguous headlines with no clear positive or negative tone.
        """

        logging.info(f"Headline is - {headline.text}")

        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system=system_text,
            messages=[{"role": "user", "content": headline.text}],
        )

        predicted_label = message.content[0].text
        print("========Start=========")
        logging.info(
            f"Input Token count: {message.usage.input_tokens}, Output Token count: {message.usage.output_tokens}, predicted_label: {predicted_label}"
        )
        print("========End=========")
        return predicted_label

    except anthropic.AuthenticationError as e:
        logging.error(
            "Error: Invalid or missing API key. Check your ANTHROPIC_API_KEY in the .env file."
        )
    except anthropic.RateLimitError as e:
        logging.error(
            "Error: Rate limit exceeded. You have sent too many requests - please wait a moment and try again."
        )


def classify_headlines(headlines: list[Headline] | None = None) -> list[Headline]:
    try:

        cloned_headlines = headlines.copy()

        for headline in cloned_headlines:

            try:
                predicted_label = None
                predicted_label_json = classify_headline(headline)

                if not predicted_label_json or (
                    isinstance(predicted_label_json, str)
                    and not predicted_label_json.strip()
                ):
                    logging.warning(
                        f"Error: No or invalid predicted label returned for headline. headline-text: {headline.text}, predicted-label: {predicted_label_json}"
                    )
                    continue

                predicted_label_dict = json.loads(predicted_label_json)
                response_label = predicted_label_dict["label"]

                if response_label not in headline.ALLOWED_LABELS:
                    logging.warning(
                        f"Error. Invalid response {response_label} for the headline: {headline.text}"
                    )

                predicted_label = (
                    response_label
                    if response_label in headline.ALLOWED_LABELS
                    else None
                )

                headline.predicted_label = predicted_label
            except json.JSONDecodeError as e:
                logging.error(
                    f"Error: Invalid json: Headline: {headline}, predicted_label_json: {predicted_label_json}"
                )
                # If the JSON doesn't parse, or the label is missing or isn't one of the three, leave predicted_label as None and continue.
                headline.predicted_label = None
            except ValueError as e:
                logging.error(
                    f"Error: Invalid value detected. Headline: {headline}, predicted_label: {predicted_label}, {e}"
                )
            except TypeError as e:
                logging.error(
                    f"Error: Invalid type detected. Headline: {headline}, predicted_label: {predicted_label}, {e}"
                )
            except KeyError as e:
                logging.error(f"Error: Invalid key. {e}")

    except ValueError as e:
        raise ValueError(f"Error: Invalid value. {e}")

    return cloned_headlines


def headline_classify_accuracy(
    headlines: list[Headline], mismatch_headlines: list[Headline]
) -> int:

    headlines = [
        headline
        for headline in headlines
        if headline.label
        or (isinstance(headline.label, str) and headline.label.strip())
    ]

    return (len(headlines) - len(mismatch_headlines)) / len(headlines)
