from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_manual_flows.test_multiple_selection.flows.flow_multiple_selection import (
	FlowMultipleSelection,
	FlowMultipleSelectionConfig,
)


class TestMultipleSelectionConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Multiple Selection")

	description = OrcraftConfigField.Text(
		default=(
			"A user action whose options are ticked, any number of them, none included.\n"
			"The flow gets the ticked options back as a tuple. With a single option the action is a yes or no."
		)
	)


class TestMultipleSelectionResult(OrcraftTestResult):
	leds = OrcraftResultField.Text(default="", label="LEDs On")
	powered = OrcraftResultField.Boolean(default=False, label="Powered")


class TestMultipleSelection(OrcraftTest):
	def __init__(self, config: TestMultipleSelectionConfig | None = None) -> None:
		super().__init__(config or TestMultipleSelectionConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestMultipleSelectionResult()

		flow = FlowMultipleSelection(FlowMultipleSelectionConfig())
		flow_result = flow.run()

		if self.handle_errors(flow_result, case.result):
			return case.result

		case.result.leds = flow_result.leds
		case.result.powered = flow_result.powered

		return case.result


def main() -> None:
	test = TestMultipleSelection()
	test.run()


if __name__ == "__main__":
	main()
