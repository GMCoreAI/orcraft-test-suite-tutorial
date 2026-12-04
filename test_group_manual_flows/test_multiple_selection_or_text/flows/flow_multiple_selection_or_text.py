from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)

FAULTS = ("No power", "No link", "Overheating")


class FlowMultipleSelectionOrTextConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Multiple Selection or Text")


class FlowMultipleSelectionOrTextResult(OrcraftTestFlowResult):
	faults = OrcraftResultField.Text(default="", label="Faults")


class FlowMultipleSelectionOrText(OrcraftTestFlow):
	result_type = FlowMultipleSelectionOrTextResult

	def __init__(self, config: FlowMultipleSelectionOrTextConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Multiple and text together: the ticked options, and a typed answer last in the tuple.
		faults = self.user_action(
			"Which faults does the board show? Tick any, and type one that is not listed.",
			options=FAULTS,
			multiple=True,
			text=True,
		)

		for fault in faults:
			if fault not in FAULTS:
				Logger.log(f"{fault} is not a listed fault: the person typed it.", color=Logger.Color.BLUE)

		self.result.faults = ", ".join(faults)
