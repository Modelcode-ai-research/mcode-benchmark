"""
Tests for branch rename command.

Ported from: apps/cli/test/commands/branch/branch_rename.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestBranchRename:
    """Tests for `gt branch rename` command."""

    def test_can_rename_a_branch(self, scene):
        """Can rename a branch."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.run_cli_command(["branch", "rename", "a1"])

        # Should not throw
        scene.repo.run_cli_command(["ls"])

        scene.repo.checkout_branch("b")

        expect_commits(scene.repo, "b, a, 1")

        scene.repo.run_cli_command(["branch", "down", "--no-interactive"])
        assert scene.repo.current_branch_name() == "a1"

        scene.repo.run_cli_command(["branch", "down", "--no-interactive"])
        assert scene.repo.current_branch_name() == "main"

    def test_renaming_branch_to_own_name_doesnt_break(self, scene):
        """Renaming a branch to its own name doesn't break."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.run_cli_command(["branch", "rename", "a"])

        # Should not throw
        scene.repo.run_cli_command(["ls"])
        scene.repo.run_cli_command(["bu"])
        expect_commits(scene.repo, "b, a, 1")

