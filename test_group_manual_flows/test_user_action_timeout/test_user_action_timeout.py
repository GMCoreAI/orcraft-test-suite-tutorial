from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_endpoints.test_multiple_endpoints_and_files_transfer.flows.flow_generate_transfer_file_solve import (
	FlowGenerateTransferFileSolve,
	FlowGenerateTransferFileSolveConfig,
)
from test_group_manual_flows.test_user_action_timeout.flows.flow_timeout import (
	FlowTimeout,
	FlowTimeoutConfig,
)


class TestUserActionTimeoutConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="User Action: Timeout")

	description = OrcraftConfigField.Text(
		default=(
			"A user action with a time limit.\n"
			"Answered in time, the test goes on to the remote flow: a maze generated on Endpoint 1, transferred, "
			"and solved on Endpoint 2.\n"
			"Left unanswered, the manual flow ends with an error when the time passes, and nothing runs on the endpoints."
		)
	)
	version = OrcraftConfigField.Text(default="2.0.0")

	endpoint_1 = OrcraftConfigField.Endpoint(default="localhost", label="Endpoint 1")
	endpoint_2 = OrcraftConfigField.Endpoint(default="localhost", label="Endpoint 2")

	maze_executable_folder = OrcraftConfigField.PackageFolder(
		default="",
		label="Maze Executable Folder",
		required=True,
		layout=OrcraftConfigField.Layout.NewRow,
	)

	timeout_sec = OrcraftConfigField.Numeric(default=10, label="Timeout (s)", layout=OrcraftConfigField.Layout.NewRow)

	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class TestUserActionTimeoutResult(OrcraftTestResult):
	maze_area = OrcraftResultField.Numeric(default=None, label="Maze Area")
	path_length = OrcraftResultField.Numeric(default=None, label="Path Length")
	area_path_ratio = OrcraftResultField.Numeric(default=None, label="Area/Path Ratio")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestUserActionTimeout(OrcraftTest):
	def __init__(self, config: TestUserActionTimeoutConfig | None = None) -> None:
		super().__init__(config or TestUserActionTimeoutConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestUserActionTimeoutResult()

		# The manual flow: it ends with an error when nobody answers in time.
		ask = FlowTimeout(FlowTimeoutConfig(timeout_sec=self.config.timeout_sec))
		ask_result = ask.run()

		if self.handle_errors(ask_result, case.result):
			return case.result

		# The remote flow, from the Endpoints group: reached only when the person answered in time.
		flow = FlowGenerateTransferFileSolve(
			FlowGenerateTransferFileSolveConfig(
				maze_executable_folder=self.config.maze_executable_folder,
				endpoint_1=self.config.endpoint_1,
				endpoint_2=self.config.endpoint_2,
				width=5,
				height=8,
			)
		)
		flow_result = flow.run()

		if self.handle_errors(flow_result, case.result):
			return case.result

		case.result.maze_area = flow_result.maze_area
		case.result.path_length = flow_result.path_length
		case.result.area_path_ratio = flow_result.area_path_ratio

		return case.result


def main() -> None:
	test = TestUserActionTimeout()
	test.run()


if __name__ == "__main__":
	main()
