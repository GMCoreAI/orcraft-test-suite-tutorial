from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
)

PORTS = ("Port 1", "Port 2", "Port 3")


class FlowSelectionConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Selection")


class FlowSelectionResult(OrcraftTestFlowResult):
	port = OrcraftResultField.Text(default="", label="Port")


class FlowSelection(OrcraftTestFlow):
	result_type = FlowSelectionResult

	def __init__(self, config: FlowSelectionConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# With options the call returns the one the person picked.
		port = self.user_action("Which port is the cable connected to?", options=PORTS)

		self.checkpoint(
			port in PORTS,
			f"The cable is in {port}",
			f"{port!r} is not one of the ports",
		)

		self.result.port = port
