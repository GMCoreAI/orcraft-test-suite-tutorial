from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)


class FlowMessageConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Message")


class FlowMessage(OrcraftTestFlow):
	def __init__(self, config: FlowMessageConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# The flow waits here for as long as it takes; its endpoints stay held meanwhile.
		self.user_action("Connect the USB cable to the board, then continue.")

		Logger.log("The cable is connected: the flow goes on.", color=Logger.Color.BLUE)
