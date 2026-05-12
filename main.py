from cleaner import clean
from reporter import generate_report

if __name__ == "__main__":
    df = clean("data/sample_data.csv")
    generate_report(df)
