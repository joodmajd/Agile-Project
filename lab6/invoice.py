"""SOLID-refactored invoice calculation and writing module."""

FEE_PER_HOUR = 1200


class RegularPolicy:
    """Standard per-credit-hour fee policy."""

    def fee(self, hours: int) -> float:
        """Return regular tuition fee."""
        return hours * FEE_PER_HOUR


class ScholarshipPolicy:
    """50% scholarship discount fee policy."""

    DISCOUNT_FACTOR = 0.5

    def fee(self, hours: int) -> float:
        """Return scholarship tuition fee."""
        return hours * FEE_PER_HOUR * self.DISCOUNT_FACTOR


class SiblingPolicy:
    """25% sibling discount off the regular fee (Task C2)."""

    DISCOUNT_FACTOR = 0.75

    def fee(self, hours: int) -> float:
        """Return sibling-discounted tuition fee."""
        return hours * FEE_PER_HOUR * self.DISCOUNT_FACTOR


class InternationalPolicy:
    """International student rate plus fixed service fee."""

    RATE = 2000
    SERVICE_FEE = 5000

    def fee(self, hours: int) -> float:
        """Return international tuition fee."""
        return hours * self.RATE + self.SERVICE_FEE


POLICIES = {
    "regular": RegularPolicy(),
    "scholarship": ScholarshipPolicy(),
    "sibling": SiblingPolicy(),
    "international": InternationalPolicy(),
}


class FileWriter:
    """Default disk writer for generated invoice text."""

    def write(self, student_id: str, text: str) -> None:
        """Write invoice text to a student-specific file."""
        with open(f"invoice_{student_id}.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


def make_invoice(student, kind: str, writer=None) -> float:
    """Calculate an invoice total and send formatted output to a writer."""
    policy = POLICIES[kind]
    total = policy.fee(student.total_hours)
    text = f"Invoice for {student.student_id}: {int(total)} EGP"
    (writer or FileWriter()).write(student.student_id, text)
    return total
