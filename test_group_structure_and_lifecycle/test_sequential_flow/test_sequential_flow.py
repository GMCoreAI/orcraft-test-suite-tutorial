from __future__ import annotations

from orcraft import (
	OrcraftTest,
	OrcraftTestCase,
	OrcraftTestConfig,
	OrcraftTestResult,
	OrcraftTestFlowConfig,
	OrcraftFlowSequence,
	OrcraftSequentialFlow,
	OrcraftSequentialStep,
	OrcraftResultField,
	OrcraftConfigField,
)

from common.maze_file_utils import run_maze_subfolder
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_delete_existing_maze_file import StepDeleteExistingMazeFile
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_generate_save import StepGenerateSave
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_load_solve import StepLoadSolve
from test_group_structure_and_lifecycle.test_sequential_flow.flows.flow_load_solve import FlowLoadSolve, FlowLoadSolveConfig


class TestSequentialFlowConfig(OrcraftTestConfig):
	name = OrcraftConfigField.Text(default="Sequential Flow")

	description = OrcraftConfigField.Text(
		default=(
			"Runs the Steps and Flows round trip as a sequence: the test prepares its steps, gives them to two flows "
			"and gives the flows to one flow sequence.\n"
			"The number of flows and steps is then known before the first one starts, "
			"so the run counts them: flow 1 of 2, step 2 of 2.\n"
			"Flow 1 deletes any earlier maze file and generates a new one; Flow 2 loads and solves it, "
			"taking the file from a step of Flow 1."
		)
	)
	version = OrcraftConfigField.Text(default="2.0.0")

	maze_executable_folder = OrcraftConfigField.PackageFolder(
		default="",
		label="Maze Executable Folder",
		required=True,
		layout=OrcraftConfigField.Layout.NewRow,
	)

	matrix = OrcraftConfigField.Matrix(
		OrcraftConfigField.Dimension("width", (5, 10)),
		OrcraftConfigField.Dimension("height", (8, 12)),
	)

	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class TestSequentialFlowResult(OrcraftTestResult):
	maze_area = OrcraftResultField.Numeric(default=None, label="Maze Area")
	path_length = OrcraftResultField.Numeric(default=None, label="Path Length")
	maze_file_path = OrcraftResultField.Text(default="", label="Maze File Path")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class TestSequentialFlow(OrcraftTest):
	def __init__(self, config: TestSequentialFlowConfig | None = None) -> None:
		super().__init__(config or TestSequentialFlowConfig())

	def _run_case(self, case: OrcraftTestCase) -> OrcraftTestResult:
		case.result = TestSequentialFlowResult()

		# Step 1: delete any existing maze file
		step_delete = OrcraftSequentialStep(
			StepDeleteExistingMazeFile,
			subfolder=run_maze_subfolder(),
			width=case.params["width"],
			height=case.params["height"],
		)

		# Step 2: generate and save the maze, to the file Step 1 will name
		step_generate = OrcraftSequentialStep(
			StepGenerateSave,
			maze_executable_folder=self.config.maze_executable_folder,
			maze_file=step_delete.result.maze_file,
			width=case.params["width"],
			height=case.params["height"],
		)

		# Step 3: load and solve the maze, from the file Step 2 will save
		step_solve = OrcraftSequentialStep(
			StepLoadSolve,
			maze_executable_folder=self.config.maze_executable_folder,
			maze_file=step_generate.result.maze_file_path,
		)

		# Flow 1: Generate / Save, given Steps 1 and 2
		flow_generate = OrcraftSequentialFlow(
			OrcraftTestFlowConfig(name="Generate / Save"),
			steps=[step_delete, step_generate],
		)

		# Flow 2: Load / Solve, given Step 3 and the step result that fills its own result field
		flow_solve = FlowLoadSolve(
			FlowLoadSolveConfig(),
			steps=[step_solve],
			results={"path_length": step_solve.result.path_length},
		)

		# Flow sequence: given both flows, it checks them and runs them in order
		flow_sequence = OrcraftFlowSequence(flows=[flow_generate, flow_solve])
		flow_sequence_result = flow_sequence.run()

		if self.handle_errors(flow_sequence_result, case.result):
			return case.result

		# After the run the steps' results are read as any step result is
		case.result.maze_area = step_generate.result.maze_area
		case.result.maze_file_path = step_generate.result.maze_file_path
		case.result.path_length = flow_solve.result.path_length

		return case.result


def main() -> None:
	test = TestSequentialFlow()
	test.run()


if __name__ == "__main__":
	main()
