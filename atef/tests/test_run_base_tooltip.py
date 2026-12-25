from types import SimpleNamespace

from atef.enums import Severity
from atef.result import Result
from atef.widgets.config.run_base import RunCheck


class FakeLabel:
    def __init__(self):
        self.tooltip = None

    def setToolTip(self, text):
        self.tooltip = text


def test_update_label_tooltip_keeps_trailing_b_and_r():
    # Regression test: rstrip('<br>') strips a character set, so a
    # reason ending in 'b' or 'r' lost those letters ("error" -> "erro").
    stub = SimpleNamespace(unicode_icons=RunCheck.unicode_icons)
    label = FakeLabel()
    results = [
        Result(severity=Severity.success, reason='all good'),
        Result(severity=Severity.error, reason='error'),
    ]
    RunCheck.update_label_tooltip(stub, label, results)
    assert label.tooltip.endswith(': error</p>')
    assert 'erro</p>' not in label.tooltip

    label = FakeLabel()
    RunCheck.update_label_tooltip(
        stub, label, [Result(severity=Severity.error, reason='bar')]
    )
    assert label.tooltip.endswith(': bar</p>')
