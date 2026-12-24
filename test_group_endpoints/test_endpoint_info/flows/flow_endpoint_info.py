from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftStepEndpointInfo,
	OrcraftConfigField,
)


class FlowEndpointInfoConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Endpoint Info")
	min_free_disk_gb = OrcraftConfigField.Numeric(default=1, label="Min Free Disk (GB)")


class FlowEndpointInfo(OrcraftTestFlow):
	def __init__(self, config: FlowEndpointInfoConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Built-in step. With no endpoint argument, run_step targets the test's
		# Test Endpoint (default: localhost) and returns that endpoint's system info.
		info_result = self.run_step(OrcraftStepEndpointInfo)

		if self.handle_errors(info_result, self.result):
			return

		# The step's result fields are plain values: the flow checks one of them.
		self.checkpoint(
			info_result.disk_free_gb >= self.config.min_free_disk_gb,
			f"{info_result.os} has {info_result.disk_free_gb} GB of free disk.",
			f"{info_result.os} has {info_result.disk_free_gb} GB of free disk, less than the {self.config.min_free_disk_gb} GB asked for.",
		)
