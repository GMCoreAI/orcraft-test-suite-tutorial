from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftConfigField,
	OrcraftLogger as Logger,
)


class FlowTimeoutConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Timeout")
	timeout_sec = OrcraftConfigField.Numeric(default=10, label="Timeout")


class FlowTimeout(OrcraftTestFlow):
	def __init__(self, config: FlowTimeoutConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# When the time passes with no answer the flow ends here, with an error that names the action.
		self.user_action(
			"Leave this unanswered and the flow gives up, or continue in time.",
			timeout_sec=self.config.timeout_sec,
		)

		Logger.log("Answered in time: the flow goes on.", color=Logger.Color.BLUE)
