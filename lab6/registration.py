"""Course registration module built test-first (TDD)."""

MAX_HOURS = 18


class RegistrationError(Exception):
    """Raised when a course registration rule is violated."""


class Student:
    """Represents a student and their registered courses."""

    def __init__(self, student_id: str) -> None:
        self.student_id = student_id
        self.courses: dict[str, int] = {}

    @property
    def total_hours(self) -> int:
        """Return total registered credit hours."""
        return sum(self.courses.values())

    def register(self, code: str, hours: int) -> None:
        """Register a course with its credit hours."""
        if code in self.courses:
            raise RegistrationError(f"{code} is already registered")
        if self.total_hours + hours > MAX_HOURS:
            raise RegistrationError("credit-hour limit is 18")
        self.courses[code] = hours

    def drop(self, code: str) -> None:
        """Drop a registered course."""
        if code not in self.courses:
            raise RegistrationError(f"{code} is not registered")
        del self.courses[code]
