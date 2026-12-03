"""WP-1 baseline contract and synthetic fixture tests (T-07, T-18, T-20, totals)."""

import pytest
from backend.app.contracts import (
    Entry,
    EntryStatus,
    SourceType,
    SyncStatus,
    compute_recorded_total_paise,
    is_possible_duplicate,
    parse_inr_to_paise,
    sanitize_csv_cell,
)


def test_inr_parsing_t20():
    assert parse_inr_to_paise("₹1,200") == 120000
    assert parse_inr_to_paise("1,00,000") == 10000000
    assert parse_inr_to_paise("₹750.50") == 75050
    with pytest.raises(ValueError):
        parse_inr_to_paise("-500")
    with pytest.raises(ValueError):
        parse_inr_to_paise("abc")


def test_csv_formula_sanitization_t18():
    assert sanitize_csv_cell("=CMD()") == "'=CMD()"
    assert sanitize_csv_cell("+1+1") == "'+1+1"
    assert sanitize_csv_cell("-100") == "'-100"
    assert sanitize_csv_cell("@SUM(A1)") == "'@SUM(A1)"
    assert sanitize_csv_cell("Tutoring session") == "Tutoring session"


def test_duplicate_matching_c04_r1():
    c04 = Entry(
        id="C04",
        source_id="csv_sep_2026",
        source_type=SourceType.CSV,
        source_ref="row-4",
        date="2026-09-10",
        amount_paise=200000,
        description="Repair job",
    )
    r1 = Entry(
        id="R1",
        source_id="receipt_r1",
        source_type=SourceType.RECEIPT,
        source_ref="image-region-1",
        date="2026-09-11",
        amount_paise=200000,
        description="Repair job",
    )
    assert is_possible_duplicate(c04, r1) is True


def test_expected_total_progression():
    entries = {
        "C01": Entry(id="C01", source_id="csv", source_type=SourceType.CSV, source_ref="r1", date="2026-09-01", amount_paise=100000, description="Tutoring"),
        "C02": Entry(id="C02", source_id="csv", source_type=SourceType.CSV, source_ref="r2", date="2026-09-05", amount_paise=150000, description="Delivery"),
        "C04": Entry(id="C04", source_id="csv", source_type=SourceType.CSV, source_ref="r4", date="2026-09-10", amount_paise=200000, description="Repair", duplicate_group_id="dup1", status=EntryStatus.NEEDS_CONFIRMATION),
        "C05": Entry(id="C05", source_id="csv", source_type=SourceType.CSV, source_ref="r5", date="2026-09-15", amount_paise=75000, description="Tutoring"),
        "C06": Entry(id="C06", source_id="csv", source_type=SourceType.CSV, source_ref="r6", date="2026-09-20", amount_paise=120000, description="Cash work"),
        "C07": Entry(id="C07", source_id="csv", source_type=SourceType.CSV, source_ref="r7", date="2026-09-25", amount_paise=50000, description="Home sale"),
        "C08": Entry(id="C08", source_id="csv", source_type=SourceType.CSV, source_ref="r8", date="2026-09-28", amount_paise=90000, description="Self transfer", status=EntryStatus.NEEDS_CONFIRMATION),
        "C09": Entry(id="C09", source_id="csv", source_type=SourceType.CSV, source_ref="r9", date="2026-09-30", amount_paise=180000, description="Delivery"),
        "R1": Entry(id="R1", source_id="r1", source_type=SourceType.RECEIPT, source_ref="img1", date="2026-09-11", amount_paise=200000, description="Repair", duplicate_group_id="dup1", status=EntryStatus.NEEDS_CONFIRMATION),
        "R2": Entry(id="R2", source_id="r2", source_type=SourceType.RECEIPT, source_ref="img2", date=None, amount_paise=65000, description="Home sale", status=EntryStatus.NEEDS_CONFIRMATION, missing_fields=["date"]),
        "V1": Entry(id="V1", source_id="v1", source_type=SourceType.VOICE, source_ref="span1", date="2026-09-12", amount_paise=80000, description="Tutoring"),
    }
    sync = {k: SyncStatus.SYNCED for k in entries}

    # Before review: ₹0
    assert compute_recorded_total_paise(list(entries.values()), sync) == 0

    # Initial review: confirm C01, C02, C05, C06, C07, C09, V1 -> ₹7,550
    for k in ("C01", "C02", "C05", "C06", "C07", "C09", "V1"):
        entries[k].status = EntryStatus.CONFIRMED
    assert compute_recorded_total_paise(list(entries.values()), sync) == 755000

    # Resolve missing date on R2 and confirm -> ₹8,200
    entries["R2"].date = "2026-09-18"
    entries["R2"].missing_fields = []
    entries["R2"].status = EntryStatus.CONFIRMED
    assert compute_recorded_total_paise(list(entries.values()), sync) == 820000

    # Resolve duplicate C04/R1 (keep both & confirm) -> ₹12,200
    for k in ("C04", "R1"):
        entries[k].duplicate_group_id = None
        entries[k].status = EntryStatus.CONFIRMED
    assert compute_recorded_total_paise(list(entries.values()), sync) == 1220000

    # Edit C05 ₹750 -> ₹700 (returns to needs_confirmation) -> ₹11,450
    # (C05 was previously confirmed at ₹750, so excluding it leaves ₹12,200 - ₹750 = ₹11,450)
    entries["C05"].amount_paise = 70000
    entries["C05"].status = EntryStatus.NEEDS_CONFIRMATION
    assert compute_recorded_total_paise(list(entries.values()), sync) == 1145000

    # Reconfirm C05 -> ₹12,150
    entries["C05"].status = EntryStatus.CONFIRMED
    assert compute_recorded_total_paise(list(entries.values()), sync) == 1215000

    # Remove C07 -> ₹11,650
    entries["C07"].status = EntryStatus.REMOVED
    assert compute_recorded_total_paise(list(entries.values()), sync) == 1165000
