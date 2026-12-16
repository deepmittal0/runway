"""Side by side questions: a table whose columns each take their own input.

The same two layouts as a matrix -- a table above the `md` breakpoint and one
card per row below it -- but each column has its own kind of control. Narrow the
window to swap between them.

`activities` uses all five kinds: radios, a dropdown, checkboxes, a text column
with two fields and a number column with two fields. Its first column is
required, which draws nothing; it is checked when the page is submitted.
`visits` is the small case: a number column with no label and a single unlabelled
field, beside a yes/no column.
"""

from edsl.questions import QuestionSideBySide
from edsl.surveys import Survey

survey = Survey(
    [
        QuestionSideBySide(
            question_name="activities",
            question_text="Tell us about each activity you did last week.",
            question_items=["Walking", "Cycling", "Swimming"],
            question_columns=[
                {
                    "key": "frequency",
                    "label": "How often?",
                    "kind": "radio",
                    "options": ["Daily", "Weekly", "Less often"],
                    "required": True,
                },
                {
                    "key": "place",
                    "label": "Where, usually?",
                    "kind": "dropdown",
                    "options": ["Park", "Street", "Gym or pool", "Somewhere else"],
                },
                {
                    "key": "reasons",
                    "label": "Why do you do it?",
                    "kind": "checkbox",
                    "options": ["Health", "Fun", "To get somewhere"],
                },
                {
                    "key": "company",
                    "label": "Anything to add?",
                    "kind": "text",
                    "fields": [
                        {"key": "who", "label": "Who's with you"},
                        {"key": "note", "label": "Notes"},
                    ],
                },
                {
                    "key": "outing",
                    "label": "Typical outing",
                    "kind": "number",
                    "fields": [
                        {"key": "km", "label": "Kilometers"},
                        {"key": "minutes", "label": "Minutes"},
                    ],
                },
            ],
        ),
        QuestionSideBySide(
            question_name="visits",
            question_text="How many hours did each visit last, and did you enjoy it?",
            question_items=["First visit", "Second visit"],
            question_columns=[
                {
                    "key": "hours",
                    "label": "",
                    "kind": "number",
                    "fields": [{"key": "h", "label": ""}],
                    "required": True,
                },
                {
                    "key": "enjoyed",
                    "label": "Enjoyed it?",
                    "kind": "radio",
                    "options": ["Yes", "No"],
                },
            ],
        ),
    ]
)
