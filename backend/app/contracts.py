"""Shared contracts for Income Story Builder (WP-1).

Matches PROJECT_SPEC.md Entry schema, State machine, Duplicate matching,
Audit-event schema, INR paise parsing, and CSV formula sanitization.
"""

from __future__ import annotations

import re
from datetime import date, datetime
from enum import Enum
from typing import Literal, Optional
from pydantic import BaseModel, Field


class SourceType(str, Enum):
    VOICE = "voice"
    RECEIPT = "receipt"
    CSV = "csv"


class EntryStatus(str, Enum):
    DRAFT = "draft"
    NEEDS_CONFIRMATION = "needs_confirmation"
    CONFIRMED = "confirmed"
    REMOVED = "removed"


class SyncStatus(str, Enum):
    QUEUED = "queued"
    SYNCING = "syncing"
    SYNCED = "synced"
    RETRYABLE_FAILURE = "retryable_failure"


class AuditAction(str, Enum):
    CONSENT_INPUT = "consent_input"
    EDIT = "edit"
    CONFIRM = "confirm"
    REMOVE = "remove"
    DUPLICATE_KEEP_BOTH = "duplicate_keep_both"
    DUPLICATE_REMOVE_ONE = "duplicate_remove_one"
    EXPORT_CONSENT = "export_consent"
    EXPORT_CREATED = "export_created"
    DELETE_ENTRY = "delete_entry"
    DELETE_SOURCE = "delete_source"
    DELETE_ALL = "delete_all"


class Entry(BaseModel):
    """Worker income entry contract."""

    id: str = Field(..., description="Client-generated stable identifier")
    source_id: str
    source_type: SourceType
    source_ref: str
    date: Optional[str] = Field(default=None, description="YYYY-MM-DD | null")
    amount_paise: Optional[int] = Field(default=None, ge=0)
    currency: Literal["INR"] = "INR"
    description: str
    category: Optional[str] = None
    category_is_suggested: bool = False
    confidence_label: str = "needs_review"
    status: EntryStatus = EntryStatus.DRAFT
    missing_fields: list[str] = Field(default_factory=list)
    duplicate_group_id: Optional[str] = None
    selected_for_export: bool = False


class AuditEvent(BaseModel):
    """Visible audit-log event (no raw source, transcript, or values)."""

    timestamp_ist: str = Field(..., description="ISO-8601 with +05:30 offset")
    action: AuditAction
    entry_ids: list[str] = Field(default_factory=list)
    field_names: list[str] = Field(default_factory=list)


def parse_inr_to_paise(raw: str) -> int:
    """Parse INR display string (e.g. '₹1,200', '1,00,000') into integer paise.

    Raises ValueError on malformed or negative values. Never uses float arithmetic.
    """
    cleaned = raw.strip().replace("₹", "").replace(",", "").replace(" ", "")
    if not cleaned or not re.fullmatch(r"\d+(\.\d{1,2})?", cleaned):
        raise ValueError(f"Invalid INR amount: {raw!r}")
    if "." in cleaned:
        rupees_str, paise_str = cleaned.split(".", 1)
        paise_str = paise_str.ljust(2, "0")
        return int(rupees_str) * 100 + int(paise_str)
    return int(cleaned) * 100


def sanitize_csv_cell(value: str) -> str:
    """Neutralize spreadsheet formula injection (=, +, -, @, tab, CR)."""
    if value and value[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + value
    return value


def is_possible_duplicate(a: Entry, b: Entry) -> bool:
    """Deterministic duplicate check: different source_id, equal amount_paise, <= 2 days apart."""
    if a.status == EntryStatus.REMOVED or b.status == EntryStatus.REMOVED:
        return False
    if a.source_id == b.source_id:
        return False
    if a.amount_paise is None or b.amount_paise is None or a.amount_paise != b.amount_paise:
        return False
    if not a.date or not b.date:
        return False
    d_a = date.fromisoformat(a.date)
    d_b = date.fromisoformat(b.date)
    return abs((d_a - d_b).days) <= 2


def compute_recorded_total_paise(
    entries: list[Entry],
    sync_statuses: Optional[dict[str, SyncStatus]] = None,
) -> int:
    """Sum amount_paise for confirmed, complete, non-duplicate, synced entries."""
    total = 0
    for e in entries:
        if e.status != EntryStatus.CONFIRMED:
            continue
        if e.missing_fields or e.duplicate_group_id is not None:
            continue
        if e.amount_paise is None or e.date is None:
            continue
        if sync_statuses is not None and sync_statuses.get(e.id) != SyncStatus.SYNCED:
            continue
        total += e.amount_paise
    return total
