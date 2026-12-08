from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftStepUserAction,
	OrcraftResultField,
	OrcraftConfigField,
)

from common.maze_size import parse_maze_size


class FlowTextEntryConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Text Entry")


class FlowTextEntryResult(OrcraftTestFlowResult):
	size = OrcraftResultField.Text(default="", label="Size")
	width = OrcraftResultField.Numeric(default=0, label="Width")
	height = OrcraftResultField.Numeric(default=0, label="Height")


class FlowTextEntry(OrcraftTestFlow):
	result_type = FlowTextEntryResult

	def __init__(self, config: FlowTextEntryConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# With text the answer is what the person typed, as a string.
		typed_result = self.run_step(
			OrcraftStepUserAction,
			message="Type the maze Endpoint 1 should generate, as width x height, for example 12 x 9.",
			text=True,
		)

		if self.handle_errors(typed_result, self.result):
			return

		typed = typed_result.answer

		self.result.size = typed

		size = parse_maze_size(typed)

		self.checkpoint(
			size is not None,
			f"{typed} is a maze size",
			f"{typed!r} is not a maze size: type it as width x height",
		)

		if size is None:
			return

		self.result.width, self.result.height = size
