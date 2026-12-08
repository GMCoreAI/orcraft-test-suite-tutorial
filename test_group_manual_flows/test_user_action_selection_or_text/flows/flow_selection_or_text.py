from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftStepUserAction,
	OrcraftResultField,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)

from common.maze_size import (
	MAZE_SIZES,
	parse_maze_size,
)


class FlowSelectionOrTextConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Selection or Text")


class FlowSelectionOrTextResult(OrcraftTestFlowResult):
	size = OrcraftResultField.Text(default="", label="Size")
	width = OrcraftResultField.Numeric(default=0, label="Width")
	height = OrcraftResultField.Numeric(default=0, label="Height")


class FlowSelectionOrText(OrcraftTestFlow):
	result_type = FlowSelectionOrTextResult

	def __init__(self, config: FlowSelectionOrTextConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Options and text together: one of the options, or an answer of the person's own.
		answer_result = self.run_step(
			OrcraftStepUserAction,
			message="Which maze should Endpoint 1 generate? Pick a size, or type another as width x height.",
			options=MAZE_SIZES,
			text=True,
		)

		if self.handle_errors(answer_result, self.result):
			return

		answer = answer_result.answer

		self.result.size = answer

		if answer not in MAZE_SIZES:
			Logger.log(f"{answer} is not a listed size: the person typed it.", color=Logger.Color.BLUE)

		size = parse_maze_size(answer)

		self.checkpoint(
			size is not None,
			f"{answer} is a maze size",
			f"{answer!r} is not a maze size: type it as width x height",
		)

		if size is None:
			return

		self.result.width, self.result.height = size
