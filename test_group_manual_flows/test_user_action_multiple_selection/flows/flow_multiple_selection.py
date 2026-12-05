from __future__ import annotations

from orcraft import (
	OrcraftTestFlow,
	OrcraftTestFlowConfig,
	OrcraftTestFlowResult,
	OrcraftResultField,
	OrcraftConfigField,
)

#: The three ways the Multiple Endpoints and Files Transfer test moves mazes between its endpoints.
ONE_FILE = "One file"
TWO_FILES = "Two files in one call"
A_FOLDER = "A folder"
WAYS = (ONE_FILE, TWO_FILES, A_FOLDER)


class FlowMultipleSelectionConfig(OrcraftTestFlowConfig):
	name = OrcraftConfigField.Text(default="Multiple Selection")


class FlowMultipleSelectionResult(OrcraftTestFlowResult):
	ways = OrcraftResultField.Text(default="", label="Ways")
	larger = OrcraftResultField.Boolean(default=False, label="Larger Mazes")


class FlowMultipleSelection(OrcraftTestFlow):
	result_type = FlowMultipleSelectionResult

	def __init__(self, config: FlowMultipleSelectionConfig) -> None:
		super().__init__(config)

	def _run_flow(self) -> None:
		# With multiple the call returns a tuple of the options the person ticked; none ticked is an empty tuple.
		ways = self.user_action(
			"How should the mazes travel from Endpoint 1 to Endpoint 2? Tick the ways to run.",
			options=WAYS,
			multiple=True,
		)

		self.result.ways = ", ".join(ways)

		self.checkpoint(bool(ways), f"{len(ways)} way(s) to run", "No way was ticked: nothing to run")

		if not ways:
			return

		# A single option makes the action a yes or no: ticked or not.
		larger = self.user_action("Choose the size of the mazes.", options=("Larger mazes: 10 x 12 in place of 5 x 8",), multiple=True)

		self.result.larger = bool(larger)
