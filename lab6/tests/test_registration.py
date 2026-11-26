"""TDD tests for course registration."""

import pytest

from registration import RegistrationError, Student


def test_register_adds_hours():
    """Rule 1: registering a course adds its credit hours."""
    student = Student("2023001")
    student.register("SET312", 3)
    assert student.total_hours == 3
