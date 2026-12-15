# Employer Outreach Tracker
**Employer partner pipeline built with Google Sheets, Python, and Power BI**

---

## The Problem

Managing employer relationships across multiple technical programs means tracking dozens of organizations at once, each at a different stage, tied to different programs, with different follow-up timelines. A contact list wasn't enough.

I needed a system that could answer four questions at any moment:
- Who have I contacted, and when?
- Which employers are stalled and need follow-up?
- Which programs have strong employer coverage, and which have gaps?
- What does the overall partnership pipeline look like right now?

No off-the-shelf tool fit the workflow, so I built one.

---

## What It Does

A three-layer pipeline that turns outreach activity into a partner dashboard:

| Layer | Tool | Function |
|---|---|---|
| **Data Entry & Storage** | Google Sheets | Single source of truth for every employer interaction |
| **Cleaning & Processing** | Python | Standardizes entries, computes follow-up flags, preps data for reporting |
| **Visualization & Reporting** | Power BI | Dashboard showing pipeline stage, program alignment, and follow-up status |

The system tracked 50+ employer contacts and was used in day-to-day partner operations.

---

## Data Tracked Per Employer

- **Contact status:** Not Contacted / Email Sent / Called / In Conversation / Partner Confirmed / Not Interested
- **Pipeline stage:** movement from prospect to confirmed partner over time
- **Program alignment:** which technical program the employer connects to
- **Last contact date and follow-up flag:** calculated field that surfaces overdue outreach
- **Meeting notes and call outcomes:** running log of each interaction
- **Event participation:** job fairs, employer spotlights, advisory boards

---

## How It Works

```
Outreach Activity (calls, emails, meetings, events)
│
▼
Google Sheets: Entry Layer
(employer, status, program, date, notes, event flags)
│
▼
Python Processing Script
- Standardizes status values and date formats
- Computes days since last contact
- Flags overdue follow-ups against a set threshold
- Exports a cleaned dataset for Power BI
│
▼
Power BI Dashboard
- Pipeline funnel (prospect → confirmed)
- Program alignment view (coverage gaps by program)
- Follow-up priority list (sorted by urgency)
- Outreach activity over time
- Exports for leadership and advisory meetings
```

---

## Dashboard Views

**1. Pipeline Funnel**
Every employer from Not Contacted to Partner Confirmed. Shows where contacts cluster and where momentum drops.

**2. Program Alignment**
Which programs have confirmed partners and which have gaps. Used to decide where to focus outreach each semester.

**3. Follow-Up Priority List**
Employers ranked by days since last contact and filtered by status. One view to work from instead of scanning the inbox.

**4. Outreach Activity Timeline**
Contact volume over time, used for leadership reporting and program documentation.

---

## Sample Tracker Data

| Employer | Program | Status | Last Contact | Follow-Up Flag | Event |
|---|---|---|---|---|---|
| Regional Energy Co. | Energy Tech | In Conversation | 2025-04-05 | | Job Fair |
| General Contractor A | Construction Tech | Partner Confirmed | 2025-04-01 | | Advisory Board |
| Electrical Contractor B | Electrical Tech | Email Sent | 2025-03-20 | ⚑ Overdue | |
| Regional Health System | Healthcare | In Conversation | 2025-04-08 | | Job Fair |
| Local Contractor C | Electrical Tech | Not Contacted | | ⚑ Not Started | |

Employer names are placeholders. Real employer data has been removed.

---

## Run It

```
pip install -r requirements.txt
python scripts/clean_and_flag.py --as-of 2025-04-10
python scripts/export_for_powerbi.py
```

`clean_and_flag.py` standardizes the raw tracker export (mixed status spellings, mixed date formats), calculates days since last contact, and flags overdue follow-ups. `export_for_powerbi.py` builds the tables the dashboard reads:

| File | Feeds |
|---|---|
| `employers.csv` | Fact table, one row per employer and program |
| `pipeline_funnel.csv` | Pipeline Funnel (each employer counted once, at its furthest stage) |
| `program_coverage.csv` | Program Alignment (confirmed partners per program, gap flag) |
| `followup_priority.csv` | Follow-Up Priority List |
| `activity_by_week.csv` | Outreach Activity Timeline |

Drop `--as-of` to evaluate follow-ups as of today.

---

## Files

```
employer-outreach-tracker/
├── config.py                     # status mapping, stage order, follow-up threshold, program list
├── data/sample_tracker.csv       # sample export with placeholder employers
├── scripts/
│   ├── clean_and_flag.py         # standardize, calculate days since contact, flag
│   └── export_for_powerbi.py     # funnel, coverage, priority, and activity tables
└── requirements.txt
```

---

## About This Code

The original tracker ran on a work Google Sheet and Power BI report, and that code is no longer available. This repo rebuilds the processing layer with sample data in place of real employer records. The results below come from the original workflow.

---

## Results

- **50+ employer contacts** tracked across multiple technical programs in one system
- Less time spent on status meetings and manual reporting
- Follow-up flags kept outreach windows from closing unnoticed
- Dashboard used in leadership reporting and advisory board documentation
- Program alignment view showed which programs lacked employer coverage and guided outreach priorities

---

## Why I Built This

Partner pipelines don't move in a straight line. They're relationship-driven and spread across many programs and contacts at once. I built this tracker to show where each relationship stood, where it stalled, and what needed attention next. That's the same thinking I bring to implementation and partner operations work.

---

## Context

Built and used in a regional workforce development role in South Texas, managing employer partnerships across multiple technical programs.

Currently completing an **MS in Business Analytics & AI** at UTRGV (in progress).

---

## Connect

**LinkedIn:** https://www.linkedin.com/in/tcaballero-83/
**Portfolio:** https://caballeroanalytics.github.io/
**Email:** tinacaballero83@gmail.com
