"""Tests for drawing questions, which this package does not draw yet.

A drawing question is one a human survey can be configured for, so it gets the
note that the preview is behind rather than the warning that the survey can't
run with people. Its page is otherwise complete, so the wording can be checked.

Runs under pytest, or directly: python tests/test_drawing.py
"""

from __future__ import annotations

from runway import render_question
from runway.question_types import get_renderer, unsupported


def test_drawing_gets_the_note_not_the_warning():
    assert "drawing" in unsupported.HUMANIZED_TYPES
    assert get_renderer("drawing") is unsupported.render
    html = render_question(
        {
            "question_type": "drawing",
            "question_name": "market",
            "question_text": "Draw supply and demand.",
            "x_range": [0, 100],
            "y_range": [0, 10],
        }
    )
    assert "No preview is available" in html
    assert "<code>drawing</code>" in html
    assert "Not supported in human surveys" not in html
    assert "Draw supply and demand." in html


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
