from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftStepUserAction,
	OrcraftResultField,
	OrcraftConfigField,
)

from common.maze_size import (
	MAZE_SIZES,
	parse_maze_size,
)


class FlowSelectionConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Selection")


class FlowSelectionResult(OrcraftTestFlowResult):
	size = OrcraftResultField.Text(default="", label="Size")
	width = OrcraftResultField.Numeric(default=0, label="Width")
	height = OrcraftResultField.Numeric(default=0, label="Height")


class FlowSelection(OrcraftTestFlow):
	result_type = FlowSelectionResult

	def __init__(self, config: FlowSelectionConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# With options the answer is the one the person picked.
		size_result = self.run_step(
			OrcraftStepUserAction,
			message="Which maze should Endpoint 1 generate, as width x height?",
			options=MAZE_SIZES,
		)

		if self.handle_errors(size_result, self.result):
			return

		size = size_result.answer

		self.result.size = size
		self.result.width, self.result.height = parse_maze_size(size)
