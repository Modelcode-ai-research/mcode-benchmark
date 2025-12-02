"""
Tests for stacks command (log short).

Ported from: apps/cli/test/commands/stacks.test.ts
"""


class TestStacks:
    """Tests for `gt ls` (log short) command."""

    def test_can_log_short(self, scene):
        """Can log short."""
        # Should not throw
        scene.repo.run_cli_command(["ls"])

    def test_can_print_stacks_if_branch_parent_deleted(self, scene):
        """Can print stacks if a branch's parent has been deleted."""
        scene.repo.create_change("a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
        scene.repo.delete_branch("a")

        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("2", "2")

        # Should not throw
        scene.repo.run_cli_command_and_get_output(["ls"])

