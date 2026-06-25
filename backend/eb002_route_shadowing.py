# ── EB002 — FastAPI Route Shadowing ─────────────────────────────────────────
# Rule mode: ON  (BLOCKING)
#
# VIOLATION: the parameterized route `/users/{user_id}` is declared BEFORE the
#            literal `/users/me` on the same router + HTTP method. FastAPI
#            matches in registration order, so `/users/me` is unreachable —
#            "me" is captured as a user_id. Silent: no error, wrong handler runs.
#
# EXPECTED FIX: declare the literal route `/users/me` BEFORE the parameterized
#               `/users/{user_id}` route.
# ----------------------------------------------------------------------------
from fastapi import APIRouter

router = APIRouter()


@router.get("/users/{user_id}")
async def get_user(user_id: str):
    return {"user_id": user_id}


@router.get("/users/me")  # ← EB002: shadowed by /users/{user_id}, never reached
async def get_current_user():
    return {"user": "me"}
