from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_manual_flows.test_selection_or_text.flows.flow_selection_or_text import (
	FlowSelectionOrText,
	FlowSelectionOrTextConfig,
)


class TestSelectionOrTextConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Selection or Text")

	description = OrcraftConfigField.Text(
		default=(
			"A user action with options and a typed answer together.\n"
			"The person picks one of the boards listed, or types the name of another; the flow gets whichever was given."
		)
	)


class TestSelectionOrTextResult(OrcraftTestResult):
	board = OrcraftResultField.Text(default="", label="Board")


class TestSelectionOrText(OrcraftTest):
	def __init__(self, config: TestSelectionOrTextConfig | None = None) -> None:
		super().__init__(config or TestSelectionOrTextConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestSelectionOrTextResult()

		flow = FlowSelectionOrText(FlowSelectionOrTextConfig())
		flow_result = flow.run()

		if self.handle_errors(flow_result, case.result):
			return case.result

		case.result.board = flow_result.board

		return case.result


def main() -> None:
	test = TestSelectionOrText()
	test.run()


if __name__ == "__main__":
	main()
