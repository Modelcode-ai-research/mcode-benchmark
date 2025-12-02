"""
Tests for branch fold command.

Ported from: apps/cli/test/commands/branch/branch_fold.test.ts
"""

import pytest

from tests.lib.assertions import expect_branches, expect_commits


class TestBranchFold:
    """Tests for `gt branch fold` command."""

    def test_cant_fold_from_trunk_or_into_trunk(self, scene):
        """Can't fold from trunk or into trunk."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "fold"])
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "fold", "--keep"])

        scene.repo.run_cli_command(["branch", "down"])

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "fold"])
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "fold", "--keep"])

    def test_can_fold_without_keep_and_restack_children(self, scene):
        """Can fold without --keep and restack children accordingly."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
        scene.repo.create_change("c", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])
        scene.repo.run_cli_command(["branch", "down", "2"])
        scene.repo.create_change("d", "d")
        scene.repo.run_cli_command(["branch", "create", "d", "-m", "d"])
        scene.repo.checkout_branch("b")

        scene.repo.run_cli_command(["branch", "fold"])
        expect_branches(scene.repo, "a, c, d, main")
        expect_commits(scene.repo, "b, a, 1")

        scene.repo.run_cli_command(["branch", "down"])
        expect_commits(scene.repo, "1")

        scene.repo.checkout_branch("c")
        expect_commits(scene.repo, "c, b, a, 1")

        scene.repo.checkout_branch("d")
        expect_commits(scene.repo, "d, b, a, 1")

    def test_can_fold_with_keep_and_restack_children(self, scene):
        """Can fold with --keep and restack children accordingly."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
        scene.repo.create_change("c", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])
        scene.repo.run_cli_command(["branch", "down", "2"])
        scene.repo.create_change("d", "d")
        scene.repo.run_cli_command(["branch", "create", "d", "-m", "d"])
        scene.repo.checkout_branch("b")

        scene.repo.run_cli_command(["branch", "fold", "--keep"])
        expect_branches(scene.repo, "b, c, d, main")
        expect_commits(scene.repo, "b, a, 1")

        scene.repo.run_cli_command(["branch", "down"])
        expect_commits(scene.repo, "1")

        scene.repo.checkout_branch("c")
        expect_commits(scene.repo, "c, b, a, 1")

        scene.repo.checkout_branch("d")
        expect_commits(scene.repo, "d, b, a, 1")

