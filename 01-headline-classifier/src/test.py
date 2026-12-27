from headline import Headline
import loader
from writer import save_json
from pathlib import Path
import logging
import os
from headline_classifier import classify_headlines, headline_classify_accuracy
from logging_config import setup_logging

if __name__ == "__main__":
    setup_logging()
    try:
        BASE_DIR = Path(__file__).resolve().parent.parent
        # Need to execute: $env:HEADLINES_CSV = "data/headlines.csv"
        csv_file_path = BASE_DIR / os.environ.get("HEADLINES_CSV")
        json_path = BASE_DIR / "data" / "headlines.json"
        logging.warning(f"csv_file_path: {csv_file_path}")
        headlines : list[Headline] = loader.load_headlines(csv_file_path)
        logging.warning(f"Length of headlines: {len(headlines)}")
        headlines = classify_headlines(headlines)
        save_json(headlines, json_path)
        mismatch_label_headline = [headline for headline in headlines if (headline.label or (isinstance(headline.label, str) and headline.label.strip())) and headline.label != headline.predicted_label]
        logging.info(f"Printing each mismatch-label headlines: {mismatch_label_headline}")

        logging.info(f"accuracy in %: {headline_classify_accuracy(headlines=headlines, mismatch_headlines=mismatch_label_headline) * 100}")
        
    except ValueError as e:
        raise ValueError(f"Value Error: {e}")
    except TypeError as e:
        raise TypeError(f"TypeError: {e}")
