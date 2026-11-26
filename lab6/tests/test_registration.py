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


def test_cannot_register_same_course_twice():
    """Rule 3: the same course cannot be registered twice."""
    student = Student("2023001")
    student.register("SET312", 3)
    with pytest.raises(RegistrationError):
        student.register("SET312", 3)


def test_drop_removes_course():
    """Rule 4: dropping a registered course removes its credit hours."""
    student = Student("2023001")
    student.register("SET312", 3)
    student.drop("SET312")
    assert student.total_hours == 0


def test_cannot_drop_unregistered_course():
    """Task A1: dropping a course that is not registered raises RegistrationError."""
    student = Student("2023001")
    with pytest.raises(RegistrationError, match="not registered"):
        student.drop("SET999")
