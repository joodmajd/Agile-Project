Feature: Practice Quiz Bank — Student Practice Quiz (Idea #5)
  As a student
  I want to take a random 10-question practice quiz on published questions
  So that I can revise a topic and review my score and explanations

  Scenario: Student takes a 10-question quiz on a topic with enough published questions
    Given there are at least 10 published questions for course "SET312" week 6
    When the student starts a practice quiz for course "SET312" week 6
    Then the quiz contains 10 unique published questions
    And submitting all answers records the attempt with a whole-percent score and explanations

  Scenario: Student is refused a quiz when a topic has fewer than 10 published questions
    Given there are fewer than 10 published questions for course "SET999" week 2
    When the student starts a practice quiz for course "SET999" week 2
    Then the system refuses the quiz with "needs at least 10 published questions"

  Scenario Outline: Whole-percent score rounding on submitted quizzes
    Given a submitted 8-question quiz with <correct> correct answers
    When the score is calculated
    Then the rounded whole-percent score is <percent>%

    Examples:
      | correct | percent |
      | 1       | 13      |
      | 4       | 50      |
      | 8       | 100     |
