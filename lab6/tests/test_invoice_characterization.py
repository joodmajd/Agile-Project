"""Characterization and unit tests for the SOLID-refactored invoice module."""

import pytest

from invoice import make_invoice
from registration import Student


@pytest.fixture
def student():
    """Return a student registered for 6 total credit hours."""
    record = Student("2023001")
    record.register("SET312", 3)
    record.register("SET472", 3)
    return record


@pytest.mark.parametrize(
    "kind, expected",
    [
        ("regular", 7200),
        ("scholarship", 3600),
        ("international", 17000),
        ("sibling", 5400),
    ],
)
def test_invoice_total(student, kind, expected, tmp_path, monkeypatch):
    """Verify invoice totals match legacy behavior plus SiblingPolicy."""
    monkeypatch.chdir(tmp_path)
    assert make_invoice(student, kind) == expected


class FakeWriter:
    """In-memory writer double to test make_invoice without disk I/O."""

    def __init__(self) -> None:
        self.saved: dict[str, str] = {}

    def write(self, student_id: str, text: str) -> None:
        """Store invoice output in memory."""
        self.saved[student_id] = text


def test_invoice_uses_injected_writer(student):
    """Verify DIP: make_invoice writes through the injected writer."""
    fake = FakeWriter()
    make_invoice(student, "regular", writer=fake)
    assert fake.saved["2023001"] == "Invoice for 2023001: 7200 EGP"
