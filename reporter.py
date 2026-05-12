import os
import matplotlib.pyplot as plt
import seaborn as sns
from openpyxl import load_workbook
from openpyxl.drawing.image import Image


OUTPUT_DIR = "output"


def _save_chart(fig, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def plot_purchase_by_country(df):
    summary = df.groupby("Country")["PurchaseAmount"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.barplot(x=summary.index, y=summary.values, ax=ax, hue=summary.index, palette="Blues_d", legend=False)
    ax.set_title("Total Purchase Amount by Country")
    ax.set_ylabel("Total ($)")
    ax.set_xlabel("Country")
    return _save_chart(fig, "purchase_by_country.png")


def plot_age_distribution(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(df["Age"].dropna(), bins=10, color="steelblue", edgecolor="white")
    ax.set_title("Customer Age Distribution")
    ax.set_xlabel("Age")
    ax.set_ylabel("Count")
    return _save_chart(fig, "age_distribution.png")


def generate_report(df, output_path="output/report.xlsx"):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Save cleaned data to Excel
    summary = df.describe(include="all").round(2)
    with open(output_path, "wb"):  # ensure file is created fresh
        pass

    with __import__("pandas").ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned Data", index=False)
        summary.to_excel(writer, sheet_name="Summary Stats")

    # Generate charts
    chart1 = plot_purchase_by_country(df)
    chart2 = plot_age_distribution(df)

    # Embed charts into Excel
    wb = load_workbook(output_path)
    ws = wb.create_sheet("Visual Report")
    ws.add_image(Image(chart1), "A1")
    ws.add_image(Image(chart2), "A25")
    wb.save(output_path)

    print(f"[Report] Saved to: {output_path}")
