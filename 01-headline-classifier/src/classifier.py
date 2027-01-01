import json
import anthropic
from anthropic import Anthropic
import logging


def parse_label(raw: str) -> str | None:
    try:
        predict_label = None
        ALLOWED_LABELS: list[str] = ["positive", "negative", "neutral"]

        raw_processed = process_response(raw)

        if (
            not raw_processed
            or not isinstance(raw_processed, str)
            or not raw_processed.strip()
        ):
            logging.warning(
                f"Error. Invalid json response to parse. json: {raw_processed}"
            )
            return predict_label

        response_obj = json.loads(raw_processed)
        response_label = response_obj["label"]

        if response_label not in ALLOWED_LABELS:
            logging.warning(f"Error. Invalid label in json response : {response_label}")
            return predict_label

        return response_label

    except json.JSONDecodeError as e:
        logging.warning(
            f"Error: JSON parse failed for the json response: {raw_processed}. {e}"
        )
    except TypeError as e:
        logging.warning(
            f"Error. Invalid request type for the json response {raw_processed}. {e}"
        )
    except KeyError as e:
        logging.warning(
            f"Error. Invalid key in response for the json response: {raw_processed}. Response: {response_obj}. {e}"
        )

    return predict_label


def classify(client: Anthropic, text: str) -> str | None:

    logging.info(f"Request received to classify the text: {text}")

    actual_label = None

    if not client or not text.strip():
        logging.warning(
            f"Invalid request for the headline - {text}; and anthropic client {client}"
        )
        return None

    message = client.messages.create(
        system='Classify the headline and return in JSON format only with the only valid key - "label" '
        "and the valid values for the label would be positive, negative, neutral. "
        "positive - conveys praise, improvement, happiness, increase in goodness, decrease in badness "
        "negative - conveys degrowth, infamous, or sadness, opposite of any postive feeling. "
        "neutral - conveys neutral facts",
        messages=[{"role": "user", "content": text}],
        max_tokens=1024,
        model="claude-sonnet-4-6",
    )

    actual_label = parse_label(message.content[0].text)

    if not actual_label:
        logging.warning(
            f"Error. Some issue encountered while classifying the headline {text}. Response received: {message.content[0].text}"
        )

    return actual_label


def process_response(response: str) -> str:

    logging.info(f"Response received for processing : {response}")

    if not response or (isinstance(response, str) and not response.strip()):
        logging.warning(f"response received for processing is empty or None")
        return response

    prefix_fence = "```"
    prefix_json = "json"
    suffix_fence = "```"

    processed_response = (
        response.strip()
        .removeprefix(prefix_fence)
        .removeprefix(prefix_json)
        .removesuffix(suffix_fence)
        .strip()
    )

    logging.info(
        f"Processed response for the response: {response} is {processed_response}"
    )

    return processed_response


def classify_all(client: Anthropic, texts: list[str]) -> list[str | None]:

    classify_all_response: list[str | None] = []

    for headline in texts:

        try:
            classify_response = classify(client, headline)
            logging.info(f"text: {headline} :: response: {classify_response}")
            classify_all_response.append(classify_response)

        # Fatal errors: stop processing - 401, 403 - Stopping as it would need investigation
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError) as e:
            logging.error(f"Fatal API error :: {e}")
            raise e

        # Bad requests require inspection - 400
        except anthropic.BadRequestError as e:
            logging.error(
                f"Error. Bad request raised for the headline: {headline} : {e}"
            )
            classify_all_response.append(None)
            # Not stopping because it would be caused becasuse of some specific headlines, not for others
            continue

        # Transient errors: SDK retries first - 429, 500
        except (
            anthropic.RateLimitError,
            anthropic.InternalServerError,
            anthropic.APIConnectionError,
        ) as e:
            logging.error(
                f"API unavailable after retries for the headlines: {headline}. Error: {e}"
            )
            classify_all_response.append(None)
            continue

        # Invalid input: skip current headline - 413, 422
        except (
            anthropic.RequestTooLargeError,
            anthropic.UnprocessableEntityError,
        ) as e:
            logging.error(f"Error. Skipping headline: {headline}. {e}")
            classify_all_response.append(None)
            continue

        except anthropic.APIStatusError as e:
            if e.status_code in [408, 409]:
                logging.error(
                    f"API status error for the headline - {headline}, status:- {e.status_code}. {e}"
                )
                classify_all_response.append(None)
                continue
            else:
                logging.error(f"API status error for the status : {e.status_code}. {e}")
                raise e

    return classify_all_response
