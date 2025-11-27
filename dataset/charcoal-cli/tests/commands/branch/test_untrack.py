"""
Tests for branch untrack command.

Ported from: apps/cli/test/commands/branch/untrack.test.ts
"""

import pytest

from tests.lib.assertions import expect_branches, expect_commits


class TestBranchUntrack:
    """Tests for `gt branch untrack` command."""

    def test_can_untrack_a_tracked_branch(self, scene):
        """Can untrack a tracked branch."""
        # Create our branches
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
        expect_branches(scene.repo, "a, b, main")
        expect_commits(scene.repo, "b, a, 1")

        # untracking doesn't actually delete the branch
        scene.repo.run_cli_command(["branch", "untrack", "b"])
        expect_branches(scene.repo, "a, b, main")

        # can't navigate from an untracked branch
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "down"])

        # can't navigate to an untracked branch
        scene.repo.checkout_branch("a")
        expect_commits(scene.repo, "a, 1")
        scene.repo.run_cli_command(["branch", "up"])
        expect_commits(scene.repo, "a, 1")

    def test_can_untrack_a_tracked_branch_with_children(self, scene):
        """Can untrack a tracked branch with children."""
        # Create our branches
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
        scene.repo.create_change("c", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])
        expect_branches(scene.repo, "a, b, c, main")
        expect_commits(scene.repo, "c, b, a, 1")

        # untracking doesn't actually delete the branches
        scene.repo.run_cli_command(["branch", "untrack", "b", "-f"])
        expect_branches(scene.repo, "a, b, c, main")

        scene.repo.checkout_branch("c")
        # can't navigate from an untracked branch
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "down"])

