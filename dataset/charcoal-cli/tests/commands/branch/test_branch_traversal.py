"""
Tests for branch traversal commands (up, down, top, bottom).

Ported from: apps/cli/test/commands/branch/branch_traversal.test.ts
"""

import pytest


def setup_stack(scene):
    """Helper to set up a stack of branches: main -> a -> b -> c."""
    scene.repo.create_change("a", "a")
    scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
    scene.repo.create_change("b", "b")
    scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
    scene.repo.create_change("c", "c")
    scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])


class TestBranchTraversal:
    """Tests for `gt branch up/down/top/bottom` commands."""

    def test_can_move_to_next_branch(self, scene):
        """Can move to next branch."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.checkout_branch("main")

        scene.repo.run_cli_command(["branch", "up", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a"

    def test_can_move_to_prev_branch(self, scene):
        """Can move to prev branch."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.run_cli_command(["branch", "down", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a"

    def test_branch_down_goes_up_to_trunk(self, scene):
        """Branch down goes up to trunk."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["branch", "down", "--no-interactive"])
        assert scene.repo.current_branch_name() == "main"

    def test_can_move_to_next_branch_with_num_steps_2(self, scene):
        """Can move to next branch with numSteps = 2."""
        setup_stack(scene)
        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["branch", "up", "2", "--no-interactive"])
        assert scene.repo.current_branch_name() == "c"

    def test_can_move_to_prev_branch_with_num_steps_2(self, scene):
        """Can move to prev branch with numSteps = 2."""
        setup_stack(scene)

        scene.repo.run_cli_command(["branch", "down", "2", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a"

    def test_can_move_to_top_of_stack(self, scene):
        """Can move to top of the stack."""
        setup_stack(scene)
        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["branch", "top", "--no-interactive"])
        assert scene.repo.current_branch_name() == "c"

    def test_can_move_to_bottom_of_stack(self, scene):
        """Can move to bottom of the stack."""
        setup_stack(scene)

        scene.repo.run_cli_command(["branch", "bottom", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a"

    def test_branch_down_moves_to_prev(self, scene):
        """branch down moves to prev."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.run_cli_command(["branch", "down", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a"

    def test_branch_up_moves_to_next(self, scene):
        """branch up moves to next."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.checkout_branch("main")

        scene.repo.run_cli_command(["branch", "up", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a"

