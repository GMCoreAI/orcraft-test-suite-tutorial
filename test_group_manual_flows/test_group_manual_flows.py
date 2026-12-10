from __future__ import annotations

from orcraft import (
	OrcraftTestGroup,
	OrcraftTestGroupConfig,
	OrcraftTestGroupResult,
	OrcraftConfigField,
)

from test_group_manual_flows.test_user_action_message.test_user_action_message import TestUserActionMessage
from test_group_manual_flows.test_user_action_selection.test_user_action_selection import TestUserActionSelection
from test_group_manual_flows.test_user_action_multiple_selection.test_user_action_multiple_selection import TestUserActionMultipleSelection
from test_group_manual_flows.test_user_action_text_entry.test_user_action_text_entry import TestUserActionTextEntry
from test_group_manual_flows.test_user_action_selection_or_text.test_user_action_selection_or_text import TestUserActionSelectionOrText
from test_group_manual_flows.test_user_action_multiple_selection_or_text.test_user_action_multiple_selection_or_text import TestUserActionMultipleSelectionOrText
from test_group_manual_flows.test_user_action_timeout.test_user_action_timeout import TestUserActionTimeout
from test_group_manual_flows.test_user_action_terminate.test_user_action_terminate import TestUserActionTerminate


class TestGroupManualFlowsConfig(OrcraftTestGroupConfig):
	name = OrcraftConfigField.Text(default="Manual Flows")
	description = OrcraftConfigField.Text(
		default=(
			"Covers flows that stop and wait for the person at the controller: "
			"a message, a selection of one or several options, a typed answer, and the ways such a wait ends.\n"
			"Every test works beside remote flows: the person's answer decides which mazes Endpoint 1 generates "
			"and how they travel to Endpoint 2, where they are solved."
		)
	)
	version = OrcraftConfigField.Text(default="2.0.0")
	tests = OrcraftConfigField.Tests(
		default_factory=lambda: [
			TestUserActionMessage(),
			TestUserActionSelection(),
			TestUserActionMultipleSelection(),
			TestUserActionTextEntry(),
			TestUserActionSelectionOrText(),
			TestUserActionMultipleSelectionOrText(),
			TestUserActionTimeout(),
			TestUserActionTerminate(),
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
