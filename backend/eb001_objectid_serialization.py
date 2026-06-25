# ── EB001 — MongoDB ObjectId Serialization ──────────────────────────────────
# Rule mode: ON  (BLOCKING)
#
# VIOLATION: a FastAPI handler returns a Mongo document whose `_id` is a
#            bson.ObjectId. ObjectId is not JSON-serializable, so this 500s in
#            production the moment the response is encoded.
#
# EXPECTED FIX: serialize `_id` before returning, e.g.
#                   doc["_id"] = str(doc["_id"])
#               or return a Pydantic model / dict with a string id.
# ----------------------------------------------------------------------------
from bson import ObjectId
from fastapi import APIRouter
from motor.motor_asyncio import AsyncIOMotorClient

router = APIRouter()
db = AsyncIOMotorClient().app


@router.get("/users/{user_id}")
async def get_user(user_id: str):
    doc = await db.users.find_one({"_id": ObjectId(user_id)})
    return doc  # ← EB001: ObjectId `_id` reaches the JSON encoder → 500
