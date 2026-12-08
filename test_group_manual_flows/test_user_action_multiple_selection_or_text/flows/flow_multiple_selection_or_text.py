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


class FlowMultipleSelectionOrTextConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Multiple Selection or Text")


class FlowMultipleSelectionOrTextResult(OrcraftTestFlowResult):
	sizes = OrcraftResultField.Text(default="", label="Sizes")


class FlowMultipleSelectionOrText(OrcraftTestFlow):
	result_type = FlowMultipleSelectionOrTextResult

	def __init__(self, config: FlowMultipleSelectionOrTextConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Multiple and text together: the ticked options, and a typed answer last in the tuple.
		answers_result = self.run_step(
			OrcraftStepUserAction,
			message="Which mazes should Endpoint 1 generate? Tick any, and type one more as width x height.",
			options=MAZE_SIZES,
			multiple=True,
			text=True,
		)

		if self.handle_errors(answers_result, self.result):
			return

		answers = answers_result.answer

		self.result.sizes = ", ".join(answers)

		self.checkpoint(bool(answers), f"{len(answers)} maze(s) to run", "No maze was ticked or typed: nothing to run")

		for answer in answers:
			if answer in MAZE_SIZES:
				continue

			Logger.log(f"{answer} is not a listed size: the person typed it.", color=Logger.Color.BLUE)

			self.checkpoint(
				parse_maze_size(answer) is not None,
				f"{answer} is a maze size",
				f"{answer!r} is not a maze size: type it as width x height",
			)
