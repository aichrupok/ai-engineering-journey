# Headline Sentiment Classifier

This project loads news headlines from a CSV file, asks Anthropic's Claude model
to classify each headline's sentiment, and writes the predictions to JSON. For
rows with an existing sentiment label, it also reports classification accuracy.

## Requirements

- Python 3.14.11 or later
- An Anthropic API key with access to the `claude-sonnet-4-6` model

## Setup

From this directory, create and activate a virtual environment, then install the
project dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\requirements.txt
```

Set your API key in the current PowerShell session:

```powershell
$env:ANTHROPIC_API_KEY = "your-api-key"
```

Alternatively, put `ANTHROPIC_API_KEY=your-api-key` in a `.env` file in this
project directory. Do not commit the API key or `.env` file.

## Input data

The CSV must have these columns:

| Column | Required | Description |
| --- | --- | --- |
| `text` | Yes | The headline text |
| `source` | Yes | The publisher or source |
| `published` | Yes | Publication date in `YYYY-MM-DD` format |
| `label` | No | Reference sentiment: `positive`, `negative`, or `neutral` |

Rows with invalid required values are skipped and logged. Blank labels are
allowed; those rows are classified, but are excluded from the accuracy
calculation.

Set `HEADLINES_CSV` to a path relative to this project directory. For the
included sample file:

```powershell
$env:HEADLINES_CSV = "data\headlines.csv"
```

For a different file, replace the path, for example:

```powershell
$env:HEADLINES_CSV = "data\my-headlines.csv"
```

## Run

With `HEADLINES_CSV` set as above, run the script from this project directory:

```powershell
python .\src\test.py
```

The script logs progress, classification errors, and accuracy for rows that
have reference labels. It makes one Claude API request per valid input row, so
the run uses your Anthropic API quota.

## Output

The results are written to `data/headlines.json`, replacing that file on each
run. Each entry contains the input fields and a `predicted_label` field:

```json
{
  "text": "Example headline",
  "source": "Example News",
  "published": "2026-12-01",
  "label": "positive",
  "predicted_label": "neutral"
}
```

## Current results and next step

The current sample run classified all 23 valid headlines. It correctly
classified **20/20 labeled headlines**; the **3 unlabeled rows are excluded**
from the accuracy score because they have no reference labels to compare
against.

This is a small, easy test set, so the result is only an initial baseline and
does not demonstrate reliable performance on more challenging data. The next
step is to evaluate the classifier on a larger set of harder headlines,
including ambiguous and nuanced examples.