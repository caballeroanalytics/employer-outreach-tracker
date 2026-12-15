"""
Standardizes the raw tracker export and adds follow-up fields.

    python scripts/clean_and_flag.py                    # uses today's date
    python scripts/clean_and_flag.py --as-of 2025-04-10 # reproduce the sample output
"""

import argparse
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402


def clean(raw: pd.DataFrame, as_of: pd.Timestamp) -> pd.DataFrame:
    df = raw.copy()
    df.columns = [c.strip() for c in df.columns]
    for col in ["Employer", "Program", "Status", "Notes", "Event"]:
        df[col] = df[col].fillna("").astype(str).str.strip()

    # One status vocabulary, whatever was typed.
    key = df["Status"].str.lower()
    unknown = sorted(set(key) - set(config.STATUS_MAP))
    if unknown:
        print(f"Unrecognized status values (left as typed): {unknown}")
    df["Status"] = key.map(config.STATUS_MAP).fillna(df["Status"])

    # Mixed date formats into real dates.
    df["Last Contact"] = pd.to_datetime(df["Last Contact"], format="mixed", errors="coerce")

    df["Days Since Contact"] = (as_of - df["Last Contact"]).dt.days.astype("Int64")

    def flag(row):
        if row["Status"] in config.CLOSED_STATUSES:
            return ""
        if row["Status"] == "Not Contacted" or pd.isna(row["Last Contact"]):
            return "Not Started"
        if row["Days Since Contact"] >= config.FOLLOW_UP_DAYS:
            return "Overdue"
        return ""

    df["Follow-Up Flag"] = df.apply(flag, axis=1)

    # Higher number = further along. Not Interested sits outside the funnel.
    stage_rank = {s: i for i, s in enumerate(config.STAGE_ORDER)}
    df["Stage Rank"] = df["Status"].map(stage_rank).astype("Int64")

    # Priority for the Monday follow-up list: overdue first, then oldest contact.
    df["Priority"] = 3
    df.loc[df["Follow-Up Flag"] == "Not Started", "Priority"] = 2
    df.loc[df["Follow-Up Flag"] == "Overdue", "Priority"] = 1
    df = df.sort_values(["Priority", "Days Since Contact"], ascending=[True, False], na_position="last")
    return df.reset_index(drop=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=config.RAW_FILE)
    parser.add_argument("--as-of", help="YYYY-MM-DD; defaults to today")
    args = parser.parse_args()

    as_of = pd.Timestamp(args.as_of) if args.as_of else pd.Timestamp.today().normalize()
    df = clean(pd.read_csv(args.input, dtype=str), as_of)

    os.makedirs(os.path.dirname(config.CLEAN_FILE), exist_ok=True)
    df.to_csv(config.CLEAN_FILE, index=False, date_format="%Y-%m-%d")

    overdue = df[df["Follow-Up Flag"] == "Overdue"]
    print(f"Cleaned {len(df)} rows as of {as_of.date()} -> {config.CLEAN_FILE}")
    print(f"Overdue: {len(overdue)} | Not started: {(df['Follow-Up Flag'] == 'Not Started').sum()}")
    if not overdue.empty:
        print(overdue[["Employer", "Program", "Status", "Days Since Contact"]].to_string(index=False))


if __name__ == "__main__":
    main()
