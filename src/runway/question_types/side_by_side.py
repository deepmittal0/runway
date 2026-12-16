"""Renderer for ``side_by_side``: a table whose columns each take their own input.

The reference mounts two views of the same rows, as matrix does: one card per
row below ``md``, and a table from ``md`` up, with the breakpoint picking one. A
cell is its column's control -- radios, a dropdown, checkboxes, or one input per
field for a text or number column -- with the cell's error slot under it.

Every radio group is named for its question, its view and the cell's row and
column indices, so the two views' groups stay apart and a row label piped from a
file (``<see file dog>``) never reaches a name. The labels a screen reader hears
join the row, the column and the field, leaving out any that are blank.

``required`` is enforced when the page is submitted and draws nothing, so it is
not read.

The markup lives in ``templates/questions/side_by_side.html`` and
``_side_by_side_cell.html``, and is verified byte-for-byte against the reference
component's server-rendered output; this module only prepares the context.
"""

from __future__ import annotations

from markupsafe import Markup

from ..blocks import prepared
from ..markdown import render_option_text, render_question_text
from ..templating import render as render_template
from .matrix import _axis, _blocks_at
from .values import as_text

TEMPLATE = "questions/side_by_side.html"


def _items(question: dict) -> list[dict[str, object]]:
    """The rows: matrix's, plus the text a cell's screen-reader label starts with."""
    item_blocks = question.get("question_items_blocks")
    return [
        {
            "text": as_text(item),
            "label_html": Markup(render_option_text(as_text(item))),
            "blocks": _blocks_at(item_blocks, index),
        }
        for index, item in enumerate(_axis(question, "question_items"))
    ]


def _columns(question: dict) -> list[dict[str, object]]:
    """Each column with what its cells draw: options for the three choice kinds,
    fields for text and number."""
    columns = []
    for column in question.get("question_columns") or []:
        label = as_text(column.get("label") or "")
        columns.append(
            {
                "label": label,
                "label_html": Markup(render_option_text(label)),
                "kind": column.get("kind"),
                "options": [
                    {
                        "value": as_text(option),
                        "label_html": Markup(render_option_text(as_text(option))),
                    }
                    for option in column.get("options") or []
                ],
                "fields": [
                    {"label": as_text(field.get("label") or "")}
                    for field in column.get("fields") or []
                ],
            }
        )
    return columns


def render(question: dict, humanize_schema: dict | None = None) -> str:
    """Render a side by side question as static HTML: both views."""
    return render_template(
        TEMPLATE,
        question_name=question.get("question_name", ""),
        question_text_html=Markup(
            render_question_text(question.get("question_text", ""))
        ),
        question_text_blocks=prepared(question.get("question_text_blocks")),
        items=_items(question),
        columns=_columns(question),
    )
