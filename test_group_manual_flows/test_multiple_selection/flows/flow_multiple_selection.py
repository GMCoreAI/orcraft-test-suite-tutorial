from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
)

LEDS = ("Power", "Link", "Fault")


class FlowMultipleSelectionConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Multiple Selection")


class FlowMultipleSelectionResult(OrcraftTestFlowResult):
	leds = OrcraftResultField.Text(default="", label="LEDs On")
	powered = OrcraftResultField.Boolean(default=False, label="Powered")


class FlowMultipleSelection(OrcraftTestFlow):
	result_type = FlowMultipleSelectionResult

	def __init__(self, config: FlowMultipleSelectionConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# With multiple the call returns a tuple of the options the person ticked; none ticked is an empty tuple.
		leds = self.user_action("Which LEDs on the board are on?", options=LEDS, multiple=True)

		self.result.leds = ", ".join(leds)

		self.checkpoint(
			"Fault" not in leds,
			"The Fault LED is off",
			"The Fault LED is on",
		)

		# A single option makes the action a yes or no: ticked or not.
		powered = self.user_action("Confirm the board's state.", options=("The board is powered",), multiple=True)

		self.result.powered = bool(powered)
