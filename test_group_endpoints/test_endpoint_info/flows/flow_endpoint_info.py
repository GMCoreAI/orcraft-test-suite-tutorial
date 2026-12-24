from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftStepEndpointInfo,
	OrcraftResultField,
	OrcraftConfigField,
)


class FlowEndpointInfoConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Endpoint Info")
	min_free_disk_gb = OrcraftConfigField.Numeric(default=1, label="Min Free Disk (GB)")


class FlowEndpointInfoResult(OrcraftTestFlowResult):
	os = OrcraftResultField.Text(default="", label="OS")
	architecture = OrcraftResultField.Text(default="", label="Architecture")
	cpu_count = OrcraftResultField.Numeric(default=0, label="CPU Count")
	ram_total_gb = OrcraftResultField.Numeric(default=0, label="RAM Total (GB)")
	disk_free_gb = OrcraftResultField.Numeric(default=0, label="Disk Free (GB)")
	security = OrcraftResultField.Text(default="", label="Security")
	license = OrcraftResultField.Text(default="", label="License")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class FlowEndpointInfo(OrcraftTestFlow):
	result_type = FlowEndpointInfoResult

	def __init__(self, config: FlowEndpointInfoConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# Built-in step. With no endpoint argument, run_step targets the test's
		# Test Endpoint (default: localhost) and returns that endpoint's system info.
		info_result = self.run_step(OrcraftStepEndpointInfo)

		if self.handle_errors(info_result, self.result):
			return

		# The values are plain fields of the step's result: a flow can decide by them.
		self.checkpoint(
			info_result.disk_free_gb >= self.config.min_free_disk_gb,
			f"{info_result.os} has {info_result.disk_free_gb} GB of free disk.",
			f"{info_result.os} has {info_result.disk_free_gb} GB of free disk, less than the {self.config.min_free_disk_gb} GB asked for.",
		)

		self.result.os = info_result.os
		self.result.architecture = info_result.architecture
		self.result.cpu_count = info_result.cpu_count
		self.result.ram_total_gb = info_result.ram_total_gb
		self.result.disk_free_gb = info_result.disk_free_gb
		self.result.security = info_result.security
		self.result.license = info_result.license
