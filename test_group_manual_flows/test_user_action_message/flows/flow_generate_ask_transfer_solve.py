from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftStepTransfer,
	OrcraftStepUserAction,
	OrcraftResultField,
	OrcraftConfigField,
)

from common.maze_file_utils import run_maze_subfolder
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_delete_existing_maze_file import StepDeleteExistingMazeFile
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_generate_save import StepGenerateSave
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_load_solve import StepLoadSolve


class FlowGenerateAskTransferSolveConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Generate -> Ask -> Transfer File -> Solve")
	maze_executable_folder = OrcraftConfigField.PackageFolder(default="", label="Maze Executable Folder")
	endpoint_1 = OrcraftConfigField.Endpoint(default="localhost", label="Endpoint 1")
	endpoint_2 = OrcraftConfigField.Endpoint(default="localhost", label="Endpoint 2")
	width = OrcraftConfigField.Numeric(default=5, label="Width")
	height = OrcraftConfigField.Numeric(default=8, label="Height")
	message = OrcraftConfigField.Text(
		default="The maze is saved on Endpoint 1. Continue to transfer it to Endpoint 2 and solve it there.",
		label="Message",
	)
	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class FlowGenerateAskTransferSolveResult(OrcraftTestFlowResult):
	maze_file_path = OrcraftResultField.Text(default="", label="Maze File Path")
	maze_area = OrcraftResultField.Numeric(default=0, label="Maze Area")
	path_length = OrcraftResultField.Numeric(default=0, label="Path Length")
	area_path_ratio = OrcraftResultField.Numeric(default=0.0, label="Area/Path Ratio")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class FlowGenerateAskTransferSolve(OrcraftTestFlow):
	result_type = FlowGenerateAskTransferSolveResult

	def __init__(self, config: FlowGenerateAskTransferSolveConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Step 1: delete any existing maze file on Endpoint 1
		step_1_result = self.run_step(
			StepDeleteExistingMazeFile,
			subfolder=run_maze_subfolder(),
			endpoint=self.config.endpoint_1,
			width=self.config.width,
			height=self.config.height,
		)

		if self.handle_errors(step_1_result, self.result):
			return

		# Step 2: generate and save the maze on Endpoint 1
		step_2_result = self.run_step(
			StepGenerateSave,
			endpoint=self.config.endpoint_1,
			maze_executable_folder=self.config.maze_executable_folder,
			maze_file=step_1_result.maze_file,
			width=self.config.width,
			height=self.config.height,
		)

		if self.handle_errors(step_2_result, self.result):
			return

		self.result.maze_file_path = step_2_result.maze_file_path
		self.result.maze_area = step_2_result.maze_area

		# The flow waits here, between its remote steps, for as long as it takes;
		# both endpoints stay held meanwhile, and the maze stays on Endpoint 1.
		ask_result = self.run_step(
			OrcraftStepUserAction,
			message=self.config.message,
		)

		if self.handle_errors(ask_result, self.result):
			return

		# Transfer the maze file from Endpoint 1 to Endpoint 2
		transfer_result = self.run_step(
			OrcraftStepTransfer,
			src_endpoint=self.config.endpoint_1,
			dst_endpoint=self.config.endpoint_2,
			paths=step_2_result.maze_file_path,
		)

		if self.handle_errors(transfer_result, self.result):
			return

		# Step 3: load and solve the transferred maze on Endpoint 2
		step_3_result = self.run_step(
			StepLoadSolve,
			endpoint=self.config.endpoint_2,
			maze_executable_folder=self.config.maze_executable_folder,
			maze_file=transfer_result.dst_paths[0],
		)

		if self.handle_errors(step_3_result, self.result):
			return

		self.result.path_length = step_3_result.path_length

		if step_3_result.path_found and step_3_result.path_length > 0:
			self.result.area_path_ratio = round(step_2_result.maze_area / step_3_result.path_length, 2)

		self.checkpoint(
			step_3_result.path_found,
			f"Path found on Endpoint 2 after the person continued: {step_3_result.path_length} step(s).",
			"No path found after the transfer.",
		)
