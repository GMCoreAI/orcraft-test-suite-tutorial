from __future__ import annotations

from orcraft import (
	OrcraftSequentialFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
)


class FlowLoadSolveConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Load / Solve")
	log_orientation = OrcraftConfigField.Format(default=OrcraftConfigField.LogTableOrientation.VERTICAL)


class FlowLoadSolveResult(OrcraftTestFlowResult):
	path_length = OrcraftResultField.Numeric(default=None, label="Path Length")
	log_orientation = OrcraftResultField.Format(default=OrcraftResultField.LogTableOrientation.VERTICAL)


class FlowLoadSolve(OrcraftSequentialFlow):
	# A sequential flow has no _run_flow: the test gives it its steps, and says
	# which step result fills each of its own result fields.
	result_type = FlowLoadSolveResult
