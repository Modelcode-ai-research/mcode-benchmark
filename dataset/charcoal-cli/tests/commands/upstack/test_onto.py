"""
Tests for upstack onto command.

Ported from: apps/cli/test/commands/upstack/onto.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestUpstackOnto:
    """Tests for `gt upstack onto` command."""

    def test_can_fix_leaf_stack_onto_main(self, scene):
        """Can fix a leaf stack onto main."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])

        scene.repo.create_change("3", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])

        scene.repo.run_cli_command(["upstack", "onto", "main"])
        expect_commits(scene.repo, "3, 1")

    def test_can_catch_merge_conflict_on_first_rebase(self, scene):
        """Can catch a merge conflict on first rebase."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("3", "a")

        scene.repo.checkout_branch("a")
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["upstack", "onto", "main"])
        assert scene.repo.rebase_in_progress() is True

