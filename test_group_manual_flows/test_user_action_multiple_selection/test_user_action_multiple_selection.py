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
from test_group_endpoints.test_multiple_endpoints_and_files_transfer.flows.flow_generate_transfer_files_solve import (
	FlowGenerateTransferFilesSolve,
	FlowGenerateTransferFilesSolveConfig,
)
from test_group_endpoints.test_multiple_endpoints_and_files_transfer.flows.flow_generate_transfer_folder_solve import (
	FlowGenerateTransferFolderSolve,
	FlowGenerateTransferFolderSolveConfig,
)
from test_group_manual_flows.test_user_action_multiple_selection.flows.flow_multiple_selection import (
	A_FOLDER,
	ONE_FILE,
	TWO_FILES,
	FlowMultipleSelection,
	FlowMultipleSelectionConfig,
)

#: The remote flow behind each way the person can tick: the three flows of the Multiple Endpoints and Files Transfer test.
REMOTE_FLOWS = {
	ONE_FILE: (FlowGenerateTransferFileSolve, FlowGenerateTransferFileSolveConfig),
	TWO_FILES: (FlowGenerateTransferFilesSolve, FlowGenerateTransferFilesSolveConfig),
	A_FOLDER: (FlowGenerateTransferFolderSolve, FlowGenerateTransferFolderSolveConfig),
}


class TestUserActionMultipleSelectionConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="User Action: Multiple Selection")

	description = OrcraftConfigField.Text(
		default=(
			"A user action with options to tick: the person ticks any number of them, and the flow gets the ticked ones back.\n"
			"The options are the three ways the Multiple Endpoints and Files Transfer test moves mazes from Endpoint 1 "
			"to Endpoint 2; the test runs the remote flow of each way the person ticked.\n"
			"A second action with one option is a yes or no: ticked, the mazes are larger."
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


class TestUserActionMultipleSelectionResult(OrcraftTestResult):
	ways = OrcraftResultField.Text(default="", label="Ways")
	larger = OrcraftResultField.Boolean(default=False, label="Larger Mazes")
	flows_run = OrcraftResultField.Numeric(default=0, label="Flows Run")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestUserActionMultipleSelection(OrcraftTest):
	def __init__(self, config: TestUserActionMultipleSelectionConfig | None = None) -> None:
		super().__init__(config or TestUserActionMultipleSelectionConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestUserActionMultipleSelectionResult()

		# The manual flow: the person answers, and the answers come back as the flow's result.
		ask = FlowMultipleSelection(FlowMultipleSelectionConfig())
		ask_result = ask.run()

		if self.handle_errors(ask_result, case.result):
			return case.result

		case.result.ways = ask_result.ways
		case.result.larger = ask_result.larger

		width, height = (10, 12) if ask_result.larger else (5, 8)

		# The remote flows, from the Endpoints group: one for each way the person ticked.
		for way in ask_result.ways.split(", "):
			flow_type, flow_config_type = REMOTE_FLOWS[way]

			flow = flow_type(
				flow_config_type(
					maze_executable_folder=self.config.maze_executable_folder,
					endpoint_1=self.config.endpoint_1,
					endpoint_2=self.config.endpoint_2,
					width=width,
					height=height,
				)
			)
			flow_result = flow.run()

			if self.handle_errors(flow_result, case.result):
				return case.result

			case.result.flows_run += 1

		return case.result


def main() -> None:
	test = TestUserActionMultipleSelection()
	test.run()


if __name__ == "__main__":
	main()
