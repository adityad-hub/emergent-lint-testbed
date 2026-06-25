# ── ruff — standard Python lint ─────────────────────────────────────────────
# Rule mode: ON  (BLOCKING)
#
# VIOLATIONS (each tagged with its ruff code). EXPECTED FIX: resolve every code
# so `ruff check` reports zero findings in this file.
# ----------------------------------------------------------------------------
import os  # ← F401: imported but unused
import json  # ← F401: imported but unused


def summarize(values):
    unused_total = 0  # ← F841: local variable assigned but never used

    if values == None:  # ← E711: comparison to None should use `is None`
        return []

    label = f"summary"  # ← F541: f-string without any placeholders

    return [v for v in values]
