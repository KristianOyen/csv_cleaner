# CSV Cleaner

Small Python functions that turn messy CSV exports into clean files.

## What it does

- Opens CSV files and detects the separator
- Cleans column names: `" Order ID "` becomes `order_id`
- Removes extra spaces in text
- Converts dates and amounts to proper formats
- Removes duplicate rows

## Example

| Before | After |
|---|---|
| `"  anna   smith "` | `Anna Smith` |
| `05/01/2026` | `2026-01-05` |
| `"$1,200.50"` | `1200.5` |

## How to run

```
pip install -r requirements.txt
python main.py
```

This reads `messy_sales.csv` and creates `clean_sales.csv`.
