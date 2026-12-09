import sqlite3
import pandas as pd
import logging

from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
import os
# Create logs folder
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Create a separate log file for every run
log_file = LOG_DIR / (
    f"etl_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.log"
)

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

load_dotenv()

DATABASE = "wellcart.db"
CSV_FILE = os.getenv(
    "HOLIDAY_CSV",
    "data/public_holidays.csv"
)


def extract_holidays():
    file_path = Path(CSV_FILE)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Holiday CSV not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    print("Holiday records extracted:", len(df))
    logging.info("Extracted %s holiday records", len(df))
    return df


def transform_holidays(df):
    df = df[["date", "name"]].copy()

    df.columns = ["holiday_date", "holiday_name"]

    df["holiday_date"] = pd.to_datetime(
        df["holiday_date"],
        errors="coerce"
    ).dt.strftime("%Y-%m-%d")

    df["holiday_name"] = (
        df["holiday_name"].astype(str).str.strip()
    )

    df = df.dropna()
    df = df[df["holiday_name"] != ""]

    df = df.drop_duplicates(
        subset=["holiday_date"]
    )

    print("Holiday records after cleaning:", len(df))
    logging.info("Cleaned holiday records: %s", len(df))
    return df


def load_holidays(df):
    conn = sqlite3.connect(DATABASE)

    try:
        cursor = conn.cursor()

        for _, row in df.iterrows():
            cursor.execute(
                """
                INSERT OR IGNORE INTO holidays
                (holiday_date, holiday_name)
                VALUES (?, ?)
                """,
                (
                    row["holiday_date"],
                    row["holiday_name"]
                )
            )

        conn.commit()

        print("Holiday data loaded successfully!")
        logging.info("Holiday dataloaded successfully")
        cursor.execute(
            "SELECT COUNT(*) FROM holidays"
        )

        print("Total holidays in database:", cursor.fetchone()[0])

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    try:
        holiday_data = extract_holidays()
        cleaned_data = transform_holidays(holiday_data)
        load_holidays(cleaned_data)
        logging.info("ETL run completed successfully")
    except Exception as error:
        logging.exception("ETL failed")
        print("ETL failed:", error)
