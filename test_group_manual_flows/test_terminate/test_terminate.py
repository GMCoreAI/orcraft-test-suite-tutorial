from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)

from test_group_manual_flows.test_terminate.flows.flow_terminate import (
	FlowTerminate,
	FlowTerminateConfig,
)


class TestTerminateConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Terminate")

	description = OrcraftConfigField.Text(
		default=(
			"Ending a test at a user action.\n"
			"Terminate ends the test there and still runs its teardown; Stop ends it at once, with no teardown.\n"
			"Press Terminate and find the teardown's line in the log."
		)
	)


class TestTerminate(OrcraftTest):
	def __init__(self, config: TestTerminateConfig | None = None) -> None:
		super().__init__(config or TestTerminateConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = OrcraftTestResult()

		flow = FlowTerminate(FlowTerminateConfig())
		flow_result = flow.run()

		self.handle_errors(flow_result, case.result)

		return case.result

	def _teardown(self) -> None:
		Logger.log("Teardown: the bench is powered down.", color=Logger.Color.CYAN)


def main() -> None:
	test = TestTerminate()
	test.run()


if __name__ == "__main__":
	main()
