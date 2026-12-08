from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftStepUserAction,
	OrcraftConfigField,
)


class FlowTimeoutConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Timeout")
	timeout_sec = OrcraftConfigField.Numeric(default=10, label="Timeout (s)")


class FlowTimeout(OrcraftTestFlow):
	def __init__(self, config: FlowTimeoutConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# When the time passes with no answer the step ends in an error that names the action, and the flow ends here.
		ask_result = self.run_step(
			OrcraftStepUserAction,
			message="Continue in time to run a maze from Endpoint 1 to Endpoint 2. Left unanswered, the flow gives up.",
			timeout_sec=self.config.timeout_sec,
		)

		if self.handle_errors(ask_result, self.result):
			return
