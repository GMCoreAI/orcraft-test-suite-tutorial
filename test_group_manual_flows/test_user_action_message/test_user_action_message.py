from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from test_group_manual_flows.test_user_action_message.flows.flow_generate_ask_transfer_solve import (
	FlowGenerateAskTransferSolve,
	FlowGenerateAskTransferSolveConfig,
)


class TestUserActionMessageConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="User Action: Message")

	description = OrcraftConfigField.Text(
		default=(
			"The simplest user action, between remote steps: the flow stops at a message and waits.\n"
			"The flow generates a maze on Endpoint 1 and asks; when the person presses Continue it transfers "
			"the maze to Endpoint 2 and solves it there.\n"
			"The steps before and after the question are the ones the Multiple Endpoints and Files Transfer test runs."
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


class TestUserActionMessageResult(OrcraftTestResult):
	maze_area = OrcraftResultField.Numeric(default=None, label="Maze Area")
	path_length = OrcraftResultField.Numeric(default=None, label="Path Length")
	area_path_ratio = OrcraftResultField.Numeric(default=None, label="Area/Path Ratio")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestUserActionMessage(OrcraftTest):
	def __init__(self, config: TestUserActionMessageConfig | None = None) -> None:
		super().__init__(config or TestUserActionMessageConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestUserActionMessageResult()

		flow = FlowGenerateAskTransferSolve(
			FlowGenerateAskTransferSolveConfig(
				maze_executable_folder=self.config.maze_executable_folder,
				endpoint_1=self.config.endpoint_1,
				endpoint_2=self.config.endpoint_2,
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
	test = TestUserActionMessage()
	test.run()


if __name__ == "__main__":
	main()
