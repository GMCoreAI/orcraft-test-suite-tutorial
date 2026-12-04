from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
)


class FlowTextEntryConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Text Entry")
	expected_voltage = OrcraftConfigField.Numeric(default=3.3, label="Expected Voltage")
	tolerance = OrcraftConfigField.Numeric(default=0.2, label="Tolerance")


class FlowTextEntryResult(OrcraftTestFlowResult):
	voltage = OrcraftResultField.Text(default="", label="Voltage")


class FlowTextEntry(OrcraftTestFlow):
	result_type = FlowTextEntryResult

	def __init__(self, config: FlowTextEntryConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# With text the call returns what the person typed, as a string.
		typed = self.user_action("Type the voltage the meter shows, in volts.", text=True)

		self.result.voltage = typed

		try:
			voltage = float(typed)
		except ValueError:
			voltage = None

		self.checkpoint(voltage is not None, f"{typed} is a number", f"{typed!r} is not a number")

		if voltage is None:
			return

		expected = float(self.config.expected_voltage)
		tolerance = float(self.config.tolerance)

		self.checkpoint(
			abs(voltage - expected) <= tolerance,
			f"{voltage} V is within {tolerance} V of {expected} V",
			f"{voltage} V is not within {tolerance} V of {expected} V",
		)
