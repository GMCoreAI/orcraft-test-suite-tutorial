from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
)

from test_group_endpoints.test_endpoint_info.flows.flow_endpoint_info import (
	FlowEndpointInfo,
	FlowEndpointInfoConfig,
)


class TestEndpointInfoConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Endpoint Info")

	description = OrcraftConfigField.Text(
		default=(
			"Reads what the Test Endpoint says about itself with the built-in endpoint info step.\n"
			"One flow runs the step and checks the endpoint's free disk against Min Free Disk.\n"
			"With the default localhost the values are the controller machine's; "
			"choose an endpoint in the run panel and they are that endpoint's."
		)
	)
	version = OrcraftConfigField.Text(default="2.1.0")

	test_endpoint = OrcraftConfigField.Endpoint(default="localhost", label="Test Endpoint")

	min_free_disk_gb = OrcraftConfigField.Numeric(default=1, label="Min Free Disk (GB)")

	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class TestEndpointInfo(OrcraftTest):
	def __init__(self, config: TestEndpointInfoConfig | None = None) -> None:
		super().__init__(config or TestEndpointInfoConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = OrcraftTestResult()

		flow = FlowEndpointInfo(FlowEndpointInfoConfig(min_free_disk_gb=self.config.min_free_disk_gb))
		flow_result = flow.run()

		self.handle_errors(flow_result, case.result)

		return case.result


def main() -> None:
	test = TestEndpointInfo()
	test.run()


if __name__ == "__main__":
	main()
