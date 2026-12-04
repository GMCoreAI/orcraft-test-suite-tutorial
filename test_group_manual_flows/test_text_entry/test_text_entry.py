from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_manual_flows.test_text_entry.flows.flow_text_entry import (
	FlowTextEntry,
	FlowTextEntryConfig,
)


class TestTextEntryConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Text Entry")

	description = OrcraftConfigField.Text(
		default=(
			"A user action that takes a typed answer: a reading only a person can take.\n"
			"The flow checks the typed voltage against the expected one, so an answer out of range fails the test."
		)
	)

	expected_voltage = OrcraftConfigField.Numeric(default=3.3, label="Expected Voltage")
	tolerance = OrcraftConfigField.Numeric(default=0.2, label="Tolerance")


class TestTextEntryResult(OrcraftTestResult):
	voltage = OrcraftResultField.Text(default="", label="Voltage")


class TestTextEntry(OrcraftTest):
	def __init__(self, config: TestTextEntryConfig | None = None) -> None:
		super().__init__(config or TestTextEntryConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestTextEntryResult()

		flow = FlowTextEntry(
			FlowTextEntryConfig(
				expected_voltage=self.config.expected_voltage,
				tolerance=self.config.tolerance,
			)
		)
		flow_result = flow.run()

		case.result.voltage = flow_result.voltage

		self.handle_errors(flow_result, case.result)

		return case.result


def main() -> None:
	test = TestTextEntry()
	test.run()


if __name__ == "__main__":
	main()
