from __future__ import annotations

from orcraft import (
	OrcraftTestGroup,
	OrcraftTestGroupConfig,
	OrcraftTestGroupResult,
	OrcraftConfigField,
)

from test_group_manual_flows.test_message.test_message import TestMessage
from test_group_manual_flows.test_selection.test_selection import TestSelection
from test_group_manual_flows.test_multiple_selection.test_multiple_selection import TestMultipleSelection
from test_group_manual_flows.test_text_entry.test_text_entry import TestTextEntry
from test_group_manual_flows.test_selection_or_text.test_selection_or_text import TestSelectionOrText
from test_group_manual_flows.test_multiple_selection_or_text.test_multiple_selection_or_text import TestMultipleSelectionOrText
from test_group_manual_flows.test_timeout.test_timeout import TestTimeout
from test_group_manual_flows.test_terminate.test_terminate import TestTerminate


class TestGroupManualFlowsConfig(OrcraftTestGroupConfig):
	name = OrcraftConfigField.Text(default="Manual Flows")
	description = OrcraftConfigField.Text(
		default=(
			"Covers flows that stop and wait for the person at the controller: "
			"a message, a selection of one or several options, a typed answer, and the ways such a wait ends."
		)
	)
	tests = OrcraftConfigField.Tests(
		default_factory=lambda: [
			TestMessage(),
			TestSelection(),
			TestMultipleSelection(),
			TestTextEntry(),
			TestSelectionOrText(),
			TestMultipleSelectionOrText(),
			TestTimeout(),
			TestTerminate(),
		]
	)

class TestGroupManualFlowsResult(OrcraftTestGroupResult):
	pass


class TestGroupManualFlows(OrcraftTestGroup):
	def __init__(self) -> None:
		super().__init__(config=TestGroupManualFlowsConfig())
		self.result = TestGroupManualFlowsResult()


def main() -> None:
	group = TestGroupManualFlows()
	group.run()


if __name__ == "__main__":
	main()
