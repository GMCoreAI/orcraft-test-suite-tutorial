from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)


class FlowTerminateConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Terminate")


class FlowTerminate(OrcraftTestFlow):
	def __init__(self, config: FlowTerminateConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		self.user_action("Press Terminate: the test ends here, and its teardown still runs.")

		# Reached only when the person pressed Continue.
		Logger.log("Continue was pressed: the flow goes on.", color=Logger.Color.BLUE)
