"""
Builds the tables the Power BI dashboard reads. Run clean_and_flag.py first.

Outputs (output/powerbi/):
    employers.csv         one row per employer-program, the fact table
    pipeline_funnel.csv   employer count at each stage (furthest stage per employer)
    program_coverage.csv  confirmed partners and active outreach per program, with gap flag
    followup_priority.csv open items sorted by urgency
    activity_by_week.csv  contacts logged per week
"""

import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402


def build_tables(df: pd.DataFrame) -> dict:
    df = df.copy()
    df["Last Contact"] = pd.to_datetime(df["Last Contact"], errors="coerce")
    for col in ["Follow-Up Flag", "Notes", "Event"]:
        df[col] = df[col].fillna("")
    df["Days Since Contact"] = df["Days Since Contact"].astype("Int64")

    # Funnel: count each employer once, at the furthest stage it reached in any program.
    in_funnel = df[df["Status"].isin(config.STAGE_ORDER)]
    furthest = in_funnel.groupby("Employer")["Stage Rank"].max()
    funnel = (
        pd.Series(config.STAGE_ORDER, name="Stage")
        .to_frame()
        .assign(Order=lambda t: t.index,
                Employers=lambda t: t["Order"].map(furthest.value_counts()).fillna(0).astype(int))
    )

    # Coverage: every program, including ones with no employers yet.
    by_prog = df.groupby("Program")
    coverage = pd.DataFrame({"Program": config.PROGRAMS}).merge(
        pd.DataFrame({
            "Confirmed Partners": by_prog.apply(lambda g: (g["Status"] == "Partner Confirmed").sum()),
            "Active Outreach": by_prog.apply(lambda g: g["Status"].isin(["Email Sent", "Called", "In Conversation"]).sum()),
            "Total Employers": by_prog["Employer"].nunique(),
        }).reset_index(),
        on="Program", how="left",
    ).fillna(0)
    for col in ["Confirmed Partners", "Active Outreach", "Total Employers"]:
        coverage[col] = coverage[col].astype(int)
    coverage["Coverage Gap"] = coverage["Confirmed Partners"].eq(0)

    priority = df[df["Follow-Up Flag"] != ""][
        ["Employer", "Program", "Status", "Last Contact", "Days Since Contact", "Follow-Up Flag", "Notes"]
    ]

    activity = (
        df.dropna(subset=["Last Contact"])
        .assign(**{"Week Start": lambda t: t["Last Contact"].dt.to_period("W-SUN").dt.start_time})
        .groupby("Week Start").size().rename("Contacts").reset_index()
    )

    return {
        "employers": df,
        "pipeline_funnel": funnel,
        "program_coverage": coverage,
        "followup_priority": priority,
        "activity_by_week": activity,
    }


def main():
    if not os.path.exists(config.CLEAN_FILE):
        sys.exit(f"{config.CLEAN_FILE} not found. Run scripts/clean_and_flag.py first.")
    df = pd.read_csv(config.CLEAN_FILE)
    os.makedirs(config.POWERBI_DIR, exist_ok=True)
    for name, table in build_tables(df).items():
        path = os.path.join(config.POWERBI_DIR, f"{name}.csv")
        table.to_csv(path, index=False, date_format="%Y-%m-%d")
        print(f"{path}: {len(table)} rows")

    gaps = pd.read_csv(os.path.join(config.POWERBI_DIR, "program_coverage.csv"))
    gaps = gaps[gaps["Coverage Gap"]]["Program"].tolist()
    print(f"Programs with no confirmed partner: {', '.join(gaps) if gaps else 'none'}")


if __name__ == "__main__":
    main()
