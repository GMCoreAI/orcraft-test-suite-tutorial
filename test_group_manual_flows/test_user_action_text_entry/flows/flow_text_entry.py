from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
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
		# With text the call returns what the person typed, as a string.
		typed = self.user_action("Type the maze Endpoint 1 should generate, as width x height, for example 12 x 9.", text=True)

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
