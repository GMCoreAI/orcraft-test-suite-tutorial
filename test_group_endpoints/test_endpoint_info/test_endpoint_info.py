from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_endpoints.test_endpoint_info.flows.flow_endpoint_info import (
	FlowEndpointInfo,
	FlowEndpointInfoConfig,
)


class TestEndpointInfoConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Endpoint Info")

	description = OrcraftConfigField.Text(
		default=(
			"Reads what the Test Endpoint says about itself with the framework's endpoint info step.\n"
			"One flow runs the step and checks the free disk against Min Free Disk; the test's result carries the "
			"operating system, architecture, CPU count, memory, free disk, security and license.\n"
			"With the default localhost the values are the controller machine's; choose an endpoint in the run panel and they are that endpoint's."
		)
	)
	version = OrcraftConfigField.Text(default="2.1.0")

	test_endpoint = OrcraftConfigField.Endpoint(default="localhost", label="Test Endpoint")

	min_free_disk_gb = OrcraftConfigField.Numeric(default=1, label="Min Free Disk (GB)")

	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class TestEndpointInfoResult(OrcraftTestResult):
	os = OrcraftResultField.Text(default="", label="OS")
	architecture = OrcraftResultField.Text(default="", label="Architecture")
	cpu_count = OrcraftResultField.Numeric(default=0, label="CPU Count")
	ram_total_gb = OrcraftResultField.Numeric(default=0, label="RAM Total (GB)")
	disk_free_gb = OrcraftResultField.Numeric(default=0, label="Disk Free (GB)")
	security = OrcraftResultField.Text(default="", label="Security")
	license = OrcraftResultField.Text(default="", label="License")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestEndpointInfo(OrcraftTest):
	def __init__(self, config: TestEndpointInfoConfig | None = None) -> None:
		super().__init__(config or TestEndpointInfoConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestEndpointInfoResult()

		flow = FlowEndpointInfo(FlowEndpointInfoConfig(min_free_disk_gb=self.config.min_free_disk_gb))
		flow_result = flow.run()

		if self.handle_errors(flow_result, case.result):
			return case.result

		case.result.os = flow_result.os
		case.result.architecture = flow_result.architecture
		case.result.cpu_count = flow_result.cpu_count
		case.result.ram_total_gb = flow_result.ram_total_gb
		case.result.disk_free_gb = flow_result.disk_free_gb
		case.result.security = flow_result.security
		case.result.license = flow_result.license

		return case.result


def main() -> None:
	test = TestEndpointInfo()
	test.run()


if __name__ == "__main__":
	main()
