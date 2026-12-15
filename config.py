"""Settings for the tracker cleaning and export scripts."""

RAW_FILE = "data/sample_tracker.csv"
CLEAN_FILE = "output/tracker_clean.csv"
POWERBI_DIR = "output/powerbi"

# Days without contact before an active employer is flagged.
FOLLOW_UP_DAYS = 14

# Map the many ways statuses get typed into one standard value.
STATUS_MAP = {
    "not contacted": "Not Contacted",
    "": "Not Contacted",
    "email sent": "Email Sent",
    "emailed": "Email Sent",
    "called": "Called",
    "in conversation": "In Conversation",
    "in convo": "In Conversation",
    "partner confirmed": "Partner Confirmed",
    "confirmed": "Partner Confirmed",
    "not interested": "Not Interested",
}

# Pipeline order, used for the funnel and for keeping the furthest stage per employer.
STAGE_ORDER = [
    "Not Contacted",
    "Email Sent",
    "Called",
    "In Conversation",
    "Partner Confirmed",
]

# Statuses that no longer need follow-up.
CLOSED_STATUSES = {"Partner Confirmed", "Not Interested"}

# Programs that should have employer coverage, including ones with no rows yet.
PROGRAMS = [
    "Automotive Tech", "Construction Tech", "Cybersecurity", "Diesel Tech",
    "Electrical Tech", "Energy Tech", "HVAC Tech", "Healthcare", "Welding Tech",
]
