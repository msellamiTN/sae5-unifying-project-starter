"""CampusFlow Agent deterministic vertical slice (no external LLM required)."""
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import json


@dataclass(frozen=True)
class Room:
    room_id: str
    tenant_id: str
    capacity: int
    equipment: frozenset[str]


@dataclass(frozen=True)
class Reservation:
    room_id: str
    tenant_id: str
    starts_at: str
    ends_at: str


def _dt(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamps must include a timezone")
    return parsed


def search_available(rooms, reservations, tenant_id, capacity_min, equipment, starts_at, ends_at):
    start, end = _dt(starts_at), _dt(ends_at)
    if end <= start:
        raise ValueError("ends_at must be after starts_at")
    matches = []
    for room in rooms:
        if room.tenant_id != tenant_id or room.capacity < capacity_min:
            continue
        if not set(equipment).issubset(room.equipment):
            continue
        conflict = any(
            r.tenant_id == tenant_id and r.room_id == room.room_id
            and start < _dt(r.ends_at) and _dt(r.starts_at) < end
            for r in reservations
        )
        if not conflict:
            matches.append(room)
    return matches


def prepare_booking(room, starts_at, ends_at, requested_by):
    """Prepare only: this function never writes a reservation."""
    proposal = {
        "proposal_id": f"proposal-{room.room_id}-{starts_at}",
        "tenant_id": room.tenant_id,
        "room_id": room.room_id,
        "starts_at": starts_at,
        "ends_at": ends_at,
        "requested_by": requested_by,
    }
    canonical = json.dumps(proposal, sort_keys=True, separators=(",", ":"))
    return {"proposal": proposal, "proposal_hash": sha256(canonical.encode()).hexdigest()}


def confirm_booking(prepared, supplied_hash, approved_by_user, tenant_id, reservations):
    """Mutation gate: requires explicit approval and unchanged proposal hash."""
    proposal = prepared["proposal"]
    canonical = json.dumps(proposal, sort_keys=True, separators=(",", ":"))
    actual_hash = sha256(canonical.encode()).hexdigest()
    if not approved_by_user:
        raise PermissionError("explicit user confirmation required")
    if supplied_hash != actual_hash or supplied_hash != prepared["proposal_hash"]:
        raise PermissionError("proposal changed after approval")
    if proposal["tenant_id"] != tenant_id:
        raise PermissionError("tenant mismatch")
    if any(
        r.tenant_id == tenant_id and r.room_id == proposal["room_id"]
        and _dt(proposal["starts_at"]) < _dt(r.ends_at)
        and _dt(r.starts_at) < _dt(proposal["ends_at"])
        for r in reservations
    ):
        raise ValueError("room is no longer available")
    reservations.append(Reservation(
        proposal["room_id"], tenant_id, proposal["starts_at"], proposal["ends_at"]
    ))
    return {"status": "CONFIRMED", "booking_id": proposal["proposal_id"]}
