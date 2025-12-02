"""
Tests for branch squash command.

Ported from: apps/cli/test/commands/branch/branch_squash.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestBranchSquash:
    """Tests for `gt branch squash` command."""

    def test_can_squash_two_commits_into_one_and_restack_child(self, scene):
        """Can squash two commits into one and restack a child."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("a2", "a2")
        scene.repo.run_cli_command(["commit", "create", "-m", "a2"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        expect_commits(scene.repo, "b, a2, a, 1")

        scene.repo.run_cli_command(["branch", "down"])
        scene.repo.run_cli_command(["branch", "squash", "-n"])
        scene.repo.run_cli_command(["branch", "up"])

        expect_commits(scene.repo, "b, a, 1")

