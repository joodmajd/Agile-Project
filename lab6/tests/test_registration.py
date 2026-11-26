"""TDD tests for course registration."""

import pytest

from registration import RegistrationError, Student


def test_register_adds_hours():
    """Rule 1: registering a course adds its credit hours."""
    student = Student("2023001")
    student.register("SET312", 3)
    assert student.total_hours == 3


def test_cannot_go_over_18_hours():
    """Rule 2: total registered hours cannot exceed 18."""
    student = Student("2023001")
    student.register("SET312", 15)
    with pytest.raises(RegistrationError):
        student.register("SET472", 4)
    assert student.total_hours == 15
