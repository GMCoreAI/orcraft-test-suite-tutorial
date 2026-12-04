from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_manual_flows.test_selection.flows.flow_selection import (
	FlowSelection,
	FlowSelectionConfig,
)


class TestSelectionConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Selection")

	description = OrcraftConfigField.Text(
		default=(
			"A user action with options: the person picks one, and the flow gets the choice back.\n"
			"The choice is an ordinary value: the flow keeps it in its result, and could as well branch on it."
		)
	)


class TestSelectionResult(OrcraftTestResult):
	port = OrcraftResultField.Text(default="", label="Port")


class TestSelection(OrcraftTest):
	def __init__(self, config: TestSelectionConfig | None = None) -> None:
		super().__init__(config or TestSelectionConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestSelectionResult()

		flow = FlowSelection(FlowSelectionConfig())
		flow_result = flow.run()

		if self.handle_errors(flow_result, case.result):
			return case.result

		case.result.port = flow_result.port

		return case.result


def main() -> None:
	test = TestSelection()
	test.run()


if __name__ == "__main__":
	main()
