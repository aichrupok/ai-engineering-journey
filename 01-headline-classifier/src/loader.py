import csv
import logging
from pathlib import Path
from headline import Headline

def load_headlines(csv_path: str | Path) -> list[Headline]:

    try :

        if not csv_path or (isinstance(csv_path, str) and not csv_path.strip()):
            logging.warning("csv_path is empty")
            return []
        
        headlines : list[Headline] = []
        
        with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row_num, row in enumerate(reader, start=2):
                try:
                    headlines.append(Headline.from_dict(row))
                except ValueError as e:
                    logging.warning(f"Invalid row in csv: {row_num} : {row}. Error : {e}")
                except TypeError as e:
                    logging.warning(f"Type error: Invalid row in : {row_num} : {row}. Error : {e}")
                except KeyError as e:
                    logging.warning(f"Key error: Invalid row in : {row_num} : {row}. Error : {e}")
            return headlines
        
    except FileNotFoundError as e:
        logging.warning(f"CSV file not found in the path {csv_path} : {e}")
        return []
    
    

if __name__ == "__main__":

    try:
        csv_file = Path(__file__).resolve().parent.parent / "data" / "headlines.csv"
        items = load_headlines(csv_file)
        logging.info(f"Loaded {len(items)} valid headlines.\n")
         
        for h in items[:5]:
            logging.info(h)

    except ValueError as e:
        raise ValueError(f"Invalid value Error: {e}")
    except TypeError as e:
        raise TypeError(f"TypeError : {e}")
    except KeyError as e:
        raise KeyError(f"KeyError : {e}")