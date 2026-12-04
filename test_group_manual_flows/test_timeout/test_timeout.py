from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
)

from test_group_manual_flows.test_timeout.flows.flow_timeout import (
	FlowTimeout,
	FlowTimeoutConfig,
)


class TestTimeoutConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Timeout")

	description = OrcraftConfigField.Text(
		default=(
			"A user action that does not wait forever.\n"
			"Leave it unanswered: after Timeout seconds the flow gives up and ends with an error. Answered in time, it goes on."
		)
	)

	timeout_sec = OrcraftConfigField.Numeric(default=10, label="Timeout")


class TestTimeout(OrcraftTest):
	def __init__(self, config: TestTimeoutConfig | None = None) -> None:
		super().__init__(config or TestTimeoutConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = OrcraftTestResult()

		flow = FlowTimeout(FlowTimeoutConfig(timeout_sec=self.config.timeout_sec))
		flow_result = flow.run()

		self.handle_errors(flow_result, case.result)

		return case.result


def main() -> None:
	test = TestTimeout()
	test.run()


if __name__ == "__main__":
	main()
