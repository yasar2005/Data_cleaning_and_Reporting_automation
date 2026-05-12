# Data Cleaning & Reporting Automation

An automated Python pipeline that cleans messy datasets and generates Excel reports with visual summaries.

## Features

- Removes duplicate rows
- Standardizes inconsistent text (names, countries)
- Validates and nullifies malformed emails
- Caps out-of-range ages
- Fills missing values intelligently (median for numerics, "Unknown" for strings)
- Generates a multi-sheet Excel report with embedded charts

## Project Structure

```
├── data/
│   └── sample_data.csv        # Input dataset (dirty)
├── output/
│   ├── report.xlsx            # Generated report (3 sheets)
│   ├── purchase_by_country.png
│   └── age_distribution.png
├── cleaner.py                 # Data cleaning pipeline
├── reporter.py                # Report & chart generation
├── main.py                    # Entry point
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The cleaned data and report will be saved to the `output/` folder.

## Output

The generated `output/report.xlsx` contains 3 sheets:

| Sheet | Description |
|---|---|
| Cleaned Data | Full cleaned dataset |
| Summary Stats | Statistical summary (`describe()`) |
| Visual Report | Bar chart + age histogram embedded |

## Tech Stack

- Python
- pandas — data cleaning
- openpyxl — Excel report generation
- matplotlib / seaborn — data visualization
