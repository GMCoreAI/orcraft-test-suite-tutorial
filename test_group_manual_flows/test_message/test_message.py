from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
)

from test_group_manual_flows.test_message.flows.flow_message import (
	FlowMessage,
	FlowMessageConfig,
)


class TestMessageConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Message")

	description = OrcraftConfigField.Text(
		default=(
			"The simplest user action: the flow stops at a message and waits.\n"
			"The person does what the message says by hand and presses Continue; the flow goes on from there."
		)
	)


class TestMessage(OrcraftTest):
	def __init__(self, config: TestMessageConfig | None = None) -> None:
		super().__init__(config or TestMessageConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = OrcraftTestResult()

		flow = FlowMessage(FlowMessageConfig())
		flow_result = flow.run()

		self.handle_errors(flow_result, case.result)

		return case.result


def main() -> None:
	test = TestMessage()
	test.run()


if __name__ == "__main__":
	main()
