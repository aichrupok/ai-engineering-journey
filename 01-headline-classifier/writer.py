import csv
import json
import logging
from headline import Headline
from pathlib import Path
from dataclasses import asdict

def save_csv(csv_path: str | Path, headlines: list[Headline]):

    headers: list[str] = ["text", "source", "published", "label"]

    with open(csv_path, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file)
        writer.writeheader(headers)
        writer.writerows(headlines)

def save_json(headlines: list[Headline], json_path : str | Path) -> None:
    try :
        data = [asdict(headline) for headline in headlines if len(headlines) > 0]
        with open(json_path, mode="w", encoding="utf-8", newline="") as file:
            json.dump(data, file, indent=2, default=str, ensure_ascii=False)

    except FileNotFoundError as e:
        logging.error(f"Could not find the path: {json_path} : {e}")

        




