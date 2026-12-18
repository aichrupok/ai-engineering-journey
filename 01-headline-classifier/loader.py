import csv
from pathlib import Path
from headline import Headline

def load_headlines(csv_path: str | Path) -> list[Headline]:
    headlines : list[Headline] = []

    with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row_num, row in enumerate(reader, start=2):
            try:
                headlines.append(Headline.from_dict(row))
            except ValueError as e:
                print(f"Invalid row in csv: {row}")

    return headlines

if __name__ == "__main__":

    csv_file = Path(__file__).resolve().parent / "data" / "headlines.csv"
    items = load_headlines(csv_file)
    print(f"Loaded {len(items)} valid headlines.\n")

    for h in items[:5]:
        print(h)


            


