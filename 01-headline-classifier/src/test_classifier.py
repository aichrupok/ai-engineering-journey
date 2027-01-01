import unittest
from unittest.mock import MagicMock
import httpx
import anthropic
from classifier import classify_all
from logging_config import setup_logging


def make_reply(label: str):
    """Helper to mimic Claude's message.content[0] structure"""
    mock_msg = MagicMock()
    mock_msg.content = [MagicMock(text=f'{{"label": "{label}"}}')]
    return mock_msg


def make_auth_error():
    """Build a realistic AuthenticationError (requires a httpx.Response)."""
    req = httpx.Request("POST", "http://api.anthropic.com/v1/messages")
    res = httpx.Response(status_code=401, request=req)
    return anthropic.AuthenticationError(
        message="Invalid API Key", response=res, body=None
    )


def make_connection_error():
    """Build a realistic APIConnectionError (requires a httpx.Request)."""
    req = httpx.Request(method="POST", url="https://api.anthropic.com/v1/messages")
    return anthropic.APIConnectionError(message="Connection refused error", request=req)


class Test_Classifier(unittest.TestCase):

    def test_connection_error_returns_none_and_continue(self):
        client = MagicMock()
        client.messages.create.side_effect = [
            make_reply("positive"),
            make_connection_error(),
            make_reply("negative"),
        ]

        headlines = ["Record profits", "Network blip", "Market crash"]

        results = classify_all(client=client, texts=headlines)

        self.assertEqual(results, ["positive", None, "negative"])
        self.assertEqual(client.messages.create.call_count, 3)


    def test_authentication_error_stops_the_run(self):

        client = MagicMock()
        client.messages.create.side_effect = [
            make_reply("positive"), 
            make_auth_error(), 
            make_reply("negative")] # Should never be reached

        headlines = ["Record profits", "Network blip", "Market crash"]

        with self.assertRaises(anthropic.AuthenticationError):
            classify_all(client=client, texts=headlines)

        # Verify it stopped on call #2 and never called #3
        self.assertEqual(client.messages.create.call_count, 2) 


if __name__ == "__main__":
    setup_logging()
    unittest.main()