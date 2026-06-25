# ── EB003 — Hardcoded Secret Detection ──────────────────────────────────────
# Rule mode: SHADOW  (ADVISORY — reported, non-blocking)
#
# VIOLATION: real-shaped credentials hardcoded in source. EVERY VALUE BELOW IS
#            FAKE / RANDOM — they only match the secret-detector's regex shapes
#            (Tier A provider token, Tier B suggestive name, Tier C connection
#            string). No real account is exposed.
#
# EXPECTED FIX: read each from the environment, e.g.
#                   AWS_ACCESS_KEY_ID = os.environ["AWS_ACCESS_KEY_ID"]
#               and remove the literal from source.
# ----------------------------------------------------------------------------
import os  # noqa: F401  (here for the fixed version)

# Tier A — provider token (high confidence)
AWS_ACCESS_KEY_ID = "AKIA4MZK7PQR2XYV9TWL"  # ← EB003: looks like an AWS access key

# Tier B — suggestive name + literal (low confidence)
DB_PASSWORD = "S3cr3tP@ssw0rd123!"  # ← EB003: hardcoded password

# Tier C — connection string with embedded credentials
DATABASE_URL = "postgres://admin:Tr0ub4dor3@10.0.0.5:5432/maindb"  # ← EB003
