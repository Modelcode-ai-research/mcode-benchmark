"""
Tests for branch restack command.

Ported from: apps/cli/test/commands/branch/restack.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestBranchRestack:
    """Tests for `gt branch restack` command."""

    def test_can_restack_one_branch(self, scene):
        """Can restack one branch."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_commit("1.5", "1.5")

        scene.repo.checkout_branch("b")
        scene.repo.run_cli_command(["branch", "restack"])

        assert scene.repo.current_branch_name() == "b"
        expect_commits(scene.repo, "b, 1.5, a, 1")

