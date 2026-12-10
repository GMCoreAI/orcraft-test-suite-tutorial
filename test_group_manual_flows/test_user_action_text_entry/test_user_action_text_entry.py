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
from test_group_manual_flows.test_user_action_text_entry.flows.flow_text_entry import (
	FlowTextEntry,
	FlowTextEntryConfig,
)


class TestUserActionTextEntryConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="User Action: Text Entry")

	description = OrcraftConfigField.Text(
		default=(
			"A user action that takes a typed answer.\n"
			"The person types a maze size; the manual flow checks that it is one, and the test gives it to the "
			"remote flow, which generates the maze on Endpoint 1, transfers it and solves it on Endpoint 2.\n"
			"An answer that is not a size fails the test before anything runs on the endpoints."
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

	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class TestUserActionTextEntryResult(OrcraftTestResult):
	size = OrcraftResultField.Text(default="", label="Size")
	maze_area = OrcraftResultField.Numeric(default=None, label="Maze Area")
	path_length = OrcraftResultField.Numeric(default=None, label="Path Length")
	area_path_ratio = OrcraftResultField.Numeric(default=None, label="Area/Path Ratio")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestUserActionTextEntry(OrcraftTest):
	def __init__(self, config: TestUserActionTextEntryConfig | None = None) -> None:
		super().__init__(config or TestUserActionTextEntryConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestUserActionTextEntryResult()

		# The manual flow: the person answers, and the answer comes back as the flow's result.
		ask = FlowTextEntry(FlowTextEntryConfig())
		ask_result = ask.run()

		if self.handle_errors(ask_result, case.result):
			return case.result

		case.result.size = ask_result.size

		# The remote flow, from the Endpoints group: the maze the person asked for,
		# generated on Endpoint 1, transferred, and solved on Endpoint 2.
		flow = FlowGenerateTransferFileSolve(
			FlowGenerateTransferFileSolveConfig(
				maze_executable_folder=self.config.maze_executable_folder,
				endpoint_1=self.config.endpoint_1,
				endpoint_2=self.config.endpoint_2,
				width=ask_result.width,
				height=ask_result.height,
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
	test = TestUserActionTextEntry()
	test.run()


if __name__ == "__main__":
	main()
