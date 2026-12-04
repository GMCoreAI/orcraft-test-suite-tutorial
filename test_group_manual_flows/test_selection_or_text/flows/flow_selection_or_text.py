from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)

BOARDS = ("Board A", "Board B")


class FlowSelectionOrTextConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Selection or Text")


class FlowSelectionOrTextResult(OrcraftTestFlowResult):
	board = OrcraftResultField.Text(default="", label="Board")


class FlowSelectionOrText(OrcraftTestFlow):
	result_type = FlowSelectionOrTextResult

	def __init__(self, config: FlowSelectionOrTextConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Options and text together: one of the options, or an answer of the person's own.
		board = self.user_action(
			"Which board is on the bench? Pick one, or type the name of another.",
			options=BOARDS,
			text=True,
		)

		if board not in BOARDS:
			Logger.log(f"{board} is not a listed board: the person typed it.", color=Logger.Color.BLUE)

		self.result.board = board
