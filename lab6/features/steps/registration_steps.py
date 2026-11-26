"""Behave step definitions for course registration."""

from behave import given, then, when

from registration import RegistrationError, Student


@given('a student with ID "{sid}"')
def step_student(context, sid):
    """Initialize a student in the scenario context."""
    context.student = Student(sid)
    context.error = None


@given("the student already has {n:d} registered hours")
def step_existing_hours(context, n):
    """Pre-register filler hours for limit checks."""
    if n:
        context.student.register("FILLER", n)


@given('the student is registered for "{code}" worth {hours:d} hours')
def step_registered(context, code, hours):
    """Pre-register a specific course."""
    context.student.register(code, hours)


@when('the student registers for "{code}" worth {hours:d} hours')
def step_register(context, code, hours):
    """Attempt to register for a course and capture any error."""
    try:
        context.student.register(code, hours)
    except RegistrationError as err:
        context.error = str(err)


@when('the student drops "{code}"')
def step_drop(context, code):
    """Attempt to drop a registered course and capture any error."""
    try:
        context.student.drop(code)
    except RegistrationError as err:
        context.error = str(err)


@then("the student has {n:d} registered hours")
def step_hours(context, n):
    """Verify the student's total registered hours."""
    assert context.student.total_hours == n


@then('the registration is refused with "{text}"')
def step_refused(context, text):
    """Verify that registration failed with the expected message."""
    assert context.error is not None and text in context.error


@then('the result is "{result}"')
def step_result(context, result):
    """Verify whether the registration attempt was accepted or refused."""
    actual = "refused" if context.error else "accepted"
    assert actual == result, actual
