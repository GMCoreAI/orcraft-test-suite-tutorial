from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_manual_flows.test_multiple_selection_or_text.flows.flow_multiple_selection_or_text import (
	FlowMultipleSelectionOrText,
	FlowMultipleSelectionOrTextConfig,
)


class TestMultipleSelectionOrTextConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Multiple Selection or Text")

	description = OrcraftConfigField.Text(
		default=(
			"A user action whose options are ticked, with a typed answer beside them.\n"
			"The person ticks any of the faults listed and may type one that is not; the flow gets them all, the typed one last."
		)
	)


class TestMultipleSelectionOrTextResult(OrcraftTestResult):
	faults = OrcraftResultField.Text(default="", label="Faults")


class TestMultipleSelectionOrText(OrcraftTest):
	def __init__(self, config: TestMultipleSelectionOrTextConfig | None = None) -> None:
		super().__init__(config or TestMultipleSelectionOrTextConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestMultipleSelectionOrTextResult()

		flow = FlowMultipleSelectionOrText(FlowMultipleSelectionOrTextConfig())
		flow_result = flow.run()

		if self.handle_errors(flow_result, case.result):
			return case.result

		case.result.faults = flow_result.faults

		return case.result


def main() -> None:
	test = TestMultipleSelectionOrText()
	test.run()


if __name__ == "__main__":
	main()
