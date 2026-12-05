from datetime import date

import pytest

from mealie_toolkit import state


@pytest.fixture(autouse=True)
def pinned_today(monkeypatch):
    """The fixtures plan meals around late September 2026. Pin "today" there, or State
    forgets those plan entries as soon as they fall out of its 60-day window."""
    monkeypatch.setattr(state, "today", lambda: date(2026, 9, 28))
