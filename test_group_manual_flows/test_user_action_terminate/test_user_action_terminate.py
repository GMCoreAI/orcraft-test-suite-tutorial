from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)

from test_group_manual_flows.test_user_action_message.flows.flow_generate_ask_transfer_solve import (
	FlowGenerateAskTransferSolve,
	FlowGenerateAskTransferSolveConfig,
)
from test_group_manual_flows.test_user_action_terminate.flows.flow_delete_maze import (
	FlowDeleteMaze,
	FlowDeleteMazeConfig,
)


class TestUserActionTerminateConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="User Action: Terminate")

	description = OrcraftConfigField.Text(
		default=(
			"Ending a test at a user action.\n"
			"The flow is the one the User Action: Message test runs: it generates a maze on Endpoint 1 and asks. "
			"Terminate ends the test there and still runs its teardown, which deletes the maze from Endpoint 1; "
			"Stop ends it at once, with no teardown.\n"
			"Press Terminate and find the teardown's step in the log."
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


class TestUserActionTerminate(OrcraftTest):
	def __init__(self, config: TestUserActionTerminateConfig | None = None) -> None:
		super().__init__(config or TestUserActionTerminateConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = OrcraftTestResult()

		flow = FlowGenerateAskTransferSolve(
			FlowGenerateAskTransferSolveConfig(
				maze_executable_folder=self.config.maze_executable_folder,
				endpoint_1=self.config.endpoint_1,
				endpoint_2=self.config.endpoint_2,
				message="Press Terminate: the test ends here, and its teardown still deletes the maze from Endpoint 1.",
			)
		)
		flow_result = flow.run()

		# Reached with a result only when the person pressed Continue.
		self.handle_errors(flow_result, case.result)

		return case.result

	def _teardown(self) -> None:
		Logger.log("Teardown: deleting the maze on Endpoint 1", color=Logger.Color.CYAN)

		# Teardown does not raise: cleanup problems should not mask case results.
		flow = FlowDeleteMaze(FlowDeleteMazeConfig(endpoint_1=self.config.endpoint_1))
		flow.run()


def main() -> None:
	test = TestUserActionTerminate()
	test.run()


if __name__ == "__main__":
	main()
