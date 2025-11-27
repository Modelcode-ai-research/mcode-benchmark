"""
Tests for branch delete command.

Ported from: apps/cli/test/commands/branch/branch_delete.test.ts
"""

import pytest

from tests.lib.assertions import expect_branches


class TestBranchDelete:
    """Tests for `gt branch delete` command."""

    def test_can_run_branch_delete(self, scene):
        """Can run branch delete."""
        branch_name = "a"

        scene.repo.create_change_and_commit("2", "2")
        scene.repo.run_cli_command([
            "branch",
            "create",
            branch_name,
            "-m",
            branch_name,
        ])
        assert scene.repo.current_branch_name() == branch_name

        scene.repo.checkout_branch("main")
        scene.repo.run_cli_command(["branch", "delete", branch_name, "-f"])
        expect_branches(scene.repo, "main")

