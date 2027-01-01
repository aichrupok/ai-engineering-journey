from anthropic import Anthropic
from logging_config import setup_logging
import logging
from dotenv import load_dotenv
import os
from classifier import classify

"""
Exception class: anthropic.APIConnectionError
Retries logged with max_retries=2: 2   total attempts: 3
Retries logged with max_retries=0: 0   total attempts: 1
Errors the SDK retries by default: By default, the SDK retries certain errors up to two times (three attempts in all). 
                                    It retries connection errors, timeouts, 
                                    408 Request Timeout, 
                                    409 Conflict, 
                                    429 Too Many Requests, 
                                    and 5xx server errors.
Is 401 (bad API key) on that list? Why or why not?
    Temporary failure (connection error, timeout, 429, 5xx): a retry may work.
    Permanent failure (401, or 400 for a bad request): a retry only wastes time. Something has to be fixed first.
"""


if __name__ == "__main__":
    setup_logging()
    load_dotenv()

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    base_url = "http://localhost:9"
    max_retries = 0

    client = Anthropic(api_key=api_key, base_url=base_url, max_retries=max_retries)

    headline: str = (
        "Global chipmaker raises full-year revenue forecast on strong AI server demand"
    )
    classify(client=client, text=headline)
