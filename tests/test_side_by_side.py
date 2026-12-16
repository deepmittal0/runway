"""Parity tests for the side by side renderer.

A side by side question is a table whose columns each take their own kind of
input -- radios, a dropdown, checkboxes, or one input per field for text and
number -- drawn as matrix's pair: one card per row below ``md``, the table from
``md`` up. What these tests hold beyond the recorded markup is what the type
does that the recording only shows once.

The markup to match is recorded from the reference component, not written here.
See ``test_choice.py`` and SPEC.md under "The goldens".

Runs under pytest, or directly: python tests/test_side_by_side.py
"""

from __future__ import annotations

import re

import goldens
from runway import inspection, render_question
from runway.question_types import RENDERERS, side_by_side, unsupported

CASES = goldens.load_cases()
GOLDENS = goldens.load_goldens()


def question_case(name: str) -> str:
    case = CASES[name]
    return render_question(case["question"], case["humanize_schema"])


def a_side_by_side(**overrides) -> dict:
    question = {
        "question_name": "activities",
        "question_type": "side_by_side",
        "question_text": "Tell us about each activity.",
        "question_items": ["Walking", "Cycling"],
        "question_columns": [
            {
                "key": "frequency",
                "label": "How often?",
                "kind": "radio",
                "options": ["Daily", "Weekly"],
            },
            {
                "key": "outing",
                "label": "Typical outing",
                "kind": "number",
                "fields": [{"key": "km", "label": "Kilometers"}],
            },
        ],
    }
    question.update(overrides)
    return question


# --------------------------------------------------------------------------
# Parity
# --------------------------------------------------------------------------


def test_side_by_side_kinds_matches_react():
    assert question_case("side_by_side_kinds") == GOLDENS["side_by_side_kinds"]


def test_side_by_side_unlabelled_matches_react():
    assert (
        question_case("side_by_side_unlabelled") == GOLDENS["side_by_side_unlabelled"]
    )


def test_side_by_side_is_registered_as_drawn():
    """The registry is what ``types`` and ``check`` read."""
    assert RENDERERS["side_by_side"] is side_by_side.render
    assert "side_by_side" in unsupported.HUMANIZED_TYPES


# --------------------------------------------------------------------------
# What the type does
# --------------------------------------------------------------------------


def test_both_views_draw_every_cell():
    """Two rows by two radios, in each view: eight radios; and one number field
    per row, in each view: four inputs."""
    html = render_question(a_side_by_side())
    assert html.count('type="radio"') == 8
    assert html.count('type="number"') == 4
    assert html.count("edsl-side-by-side-card ") == 2
    assert html.count('<tr class="edsl-side-by-side-row">') == 2


def test_every_cell_is_its_own_group_in_each_view():
    """A radio name is one group, so each cell has its own, and the hidden
    view's never joins the visible one's."""
    html = render_question(a_side_by_side())
    names = sorted(set(re.findall(r'name="([^"]+)"', html)))
    assert names == [
        "activities_stack_0_0",
        "activities_stack_1_0",
        "activities_table_0_0",
        "activities_table_1_0",
    ]


def test_a_piped_row_label_never_reaches_a_name():
    html = render_question(a_side_by_side(question_items=["<see file dog>", "Cat"]))
    assert all("see" not in n for n in re.findall(r'name="([^"]+)"', html))


def test_a_blank_column_label_draws_no_card_heading():
    question = a_side_by_side()
    question["question_columns"][0]["label"] = ""
    html = render_question(question)
    assert html.count("edsl-side-by-side-card-column") == 2  # the number column's
    assert 'aria-label="Walking"' in html


def test_required_draws_nothing():
    """It is checked when the page is submitted."""
    question = a_side_by_side()
    required = a_side_by_side()
    required["question_columns"][0]["required"] = True
    assert render_question(required) == render_question(question)


def test_it_is_reported_as_drawn():
    """What ``check`` reports: drawn, with no reason to give."""
    question = a_side_by_side()
    assert inspection.classify(question) == "drawn"
    assert "reason" not in inspection.describe(question, 1)


def _main() -> int:
    failures = 0
    for name, fn in sorted(globals().items()):
        if not name.startswith("test_") or not callable(fn):
            continue
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc or '(assertion failed)'}")
        else:
            print(f"ok   {name}")
    print("\n" + ("all passed" if not failures else f"{failures} failure(s)"))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(_main())
