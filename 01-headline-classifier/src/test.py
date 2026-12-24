from headline import Headline
import loader
from writer import save_json
from pathlib import Path
import logging
import os

if __name__ == "__main__":
    try:
        BASE_DIR = Path(__file__).resolve().parent.parent
        # Need to execute: $env:HEADLINES_CSV = "data/headlines.csv"
        csv_file_path = BASE_DIR / os.environ.get("HEADLINES_CSV")
        json_path = BASE_DIR / "data" / "headlines.json"
        logging.warning(f"csv_file_path: {csv_file_path}")
        headlines : list[Headline] = loader.load_headlines(csv_file_path)
        logging.warning(f"Length of headlines: {len(headlines)}")
        save_json(headlines, json_path)
    except ValueError as e:
        raise ValueError(f"Value Error: {e}")
    except TypeError as e:
        raise TypeError(f"TypeError: {e}")