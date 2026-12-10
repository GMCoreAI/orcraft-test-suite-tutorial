from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftConfigField,
)

from common.maze_file_utils import run_maze_subfolder
from test_group_structure_and_lifecycle.test_steps_and_flows.steps.step_delete_existing_maze_file import StepDeleteExistingMazeFile


class FlowDeleteMazeConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Delete Maze")
	endpoint_1 = OrcraftConfigField.Endpoint(default="localhost", label="Endpoint 1")
	width = OrcraftConfigField.Numeric(default=5, label="Width")
	height = OrcraftConfigField.Numeric(default=8, label="Height")


class FlowDeleteMaze(OrcraftTestFlow):
	def __init__(self, config: FlowDeleteMazeConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# The maze the test generated on Endpoint 1 is deleted there.
		step_result = self.run_step(
			StepDeleteExistingMazeFile,
			subfolder=run_maze_subfolder(),
			endpoint=self.config.endpoint_1,
			width=self.config.width,
			height=self.config.height,
		)

		self.handle_errors(step_result, self.result)
