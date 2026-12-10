from __future__ import annotations

from orcraft import (
	OrcraftTestGroup,
	OrcraftTestGroupConfig,
	OrcraftTestGroupResult,
	OrcraftConfigField,
)

from test_group_structure_and_lifecycle.test_steps_and_flows.test_steps_and_flows import TestStepsAndFlows
from test_group_structure_and_lifecycle.test_sequential_flow.test_sequential_flow import TestSequentialFlow
from test_group_structure_and_lifecycle.test_setup_and_teardown.test_setup_and_teardown import TestSetupAndTeardown
from test_group_structure_and_lifecycle.test_cycle_setup_and_teardown.test_cycle_setup_and_teardown import TestCycleSetupAndTeardown
from test_group_structure_and_lifecycle.test_case_setup_and_teardown.test_case_setup_and_teardown import TestCaseSetupAndTeardown


class TestGroupStructureAndLifecycleConfig(OrcraftTestGroupConfig):
	name = OrcraftConfigField.Text(default="Structure and Lifecycle")
	description = OrcraftConfigField.Text(
		default=(
			"Shows how a test is built (structure) and when its optional hooks run (lifecycle).\n"
			"Steps and Flows composes a test body from reusable steps and flows.\n"
			"Sequential Flow gives a test its flows and a flow its steps as lists, so the run counts them.\n"
			"The setup/teardown tests then add one lifecycle scope at a time — test, then "
			"test cycle, then case — so each test is a strict superset of the previous one."
		)
	)
	version = OrcraftConfigField.Text(default="2.0.0")
	tests = OrcraftConfigField.Tests(
		default_factory=lambda: [
			TestStepsAndFlows(),
			TestSequentialFlow(),
			TestSetupAndTeardown(),
			TestCycleSetupAndTeardown(),
			TestCaseSetupAndTeardown(),
		]
	)


class TestGroupStructureAndLifecycleResult(OrcraftTestGroupResult):
	pass


class TestGroupStructureAndLifecycle(OrcraftTestGroup):
	def __init__(self) -> None:
		super().__init__(config=TestGroupStructureAndLifecycleConfig())
		self.result = TestGroupStructureAndLifecycleResult()


def main() -> None:
	group = TestGroupStructureAndLifecycle()
	group.run()


if __name__ == "__main__":
	main()
