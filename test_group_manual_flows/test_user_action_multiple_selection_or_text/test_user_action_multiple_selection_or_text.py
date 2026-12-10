from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestCase,
	OrcraftConfigField,
	OrcraftResultField,
)

from common.maze_size import parse_maze_size
from test_group_endpoints.test_multiple_endpoints_and_files_transfer.flows.flow_generate_transfer_file_solve import (
	FlowGenerateTransferFileSolve,
	FlowGenerateTransferFileSolveConfig,
)
from test_group_manual_flows.test_user_action_multiple_selection_or_text.flows.flow_multiple_selection_or_text import (
	FlowMultipleSelectionOrText,
	FlowMultipleSelectionOrTextConfig,
)


class TestUserActionMultipleSelectionOrTextConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="User Action: Multiple Selection or Text")

	description = OrcraftConfigField.Text(
		default=(
			"A user action with options to tick and a typed answer: the person ticks any of the options and can add an answer of their own.\n"
			"The manual flow gets the maze sizes back, and the test runs the remote flow once for each: "
			"generated on Endpoint 1, transferred, solved on Endpoint 2."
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


class TestUserActionMultipleSelectionOrTextResult(OrcraftTestResult):
	sizes = OrcraftResultField.Text(default="", label="Sizes")
	mazes_solved = OrcraftResultField.Numeric(default=0, label="Mazes Solved")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestUserActionMultipleSelectionOrText(OrcraftTest):
	def __init__(self, config: TestUserActionMultipleSelectionOrTextConfig | None = None) -> None:
		super().__init__(config or TestUserActionMultipleSelectionOrTextConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestUserActionMultipleSelectionOrTextResult()

		# The manual flow: the person answers, and the answers come back as the flow's result.
		ask = FlowMultipleSelectionOrText(FlowMultipleSelectionOrTextConfig())
		ask_result = ask.run()

		if self.handle_errors(ask_result, case.result):
			return case.result

		case.result.sizes = ask_result.sizes

		# The remote flow, from the Endpoints group, once for each maze the person asked for.
		for size in ask_result.sizes.split(", "):
			width, height = parse_maze_size(size)

			flow = FlowGenerateTransferFileSolve(
				FlowGenerateTransferFileSolveConfig(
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

			case.result.mazes_solved += 1

		return case.result


def main() -> None:
	test = TestUserActionMultipleSelectionOrText()
	test.run()


if __name__ == "__main__":
	main()
