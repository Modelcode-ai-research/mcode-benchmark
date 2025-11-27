"""
Tests for downstack restack command.

Ported from: apps/cli/test/commands/downstack/restack.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestDownstackRestack:
    """Tests for `gt downstack restack` command."""

    def test_can_restack_stack_of_three_branches(self, scene):
        """Can restack a stack of three branches."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])
        scene.repo.create_change_and_commit("2.5", "a.5")

        scene.repo.create_change("3", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])
        scene.repo.create_change_and_commit("3.5", "b.5")

        scene.repo.create_change("4", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "4"])

        expect_commits(scene.repo, "4, 3.5, 3, 2.5, 2, 1")

        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("1.5", "main")
        assert ", ".join(scene.repo.list_current_branch_commit_messages()[:2]) == "1.5, 1"

        scene.repo.checkout_branch("c")
        scene.repo.run_cli_command(["downstack", "restack"])

        assert scene.repo.current_branch_name() == "c"

        scene.repo.checkout_branch("c")
        expect_commits(scene.repo, "4, 3.5, 3, 2.5, 2, 1.5, 1")

    def test_can_handle_merge_conflicts(self, scene):
        """Can handle merge conflicts."""
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])

        scene.repo.create_change("3")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("1.5")

        scene.repo.checkout_branch("b")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["downstack", "restack"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue", "-q"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue", "-q"])

        assert scene.repo.rebase_in_progress() is False
        assert scene.repo.current_branch_name() == "b"

        assert ", ".join(scene.repo.list_current_branch_commit_messages()[:4]) == "3, 2, 1.5, 1"

    def test_can_restack_one_specific_stack(self, scene):
        """Can restack one specific stack."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_commit("1.5", "1.5")

        scene.repo.checkout_branch("b")
        scene.repo.run_cli_command(["downstack", "restack"])

        assert scene.repo.current_branch_name() == "b"
        expect_commits(scene.repo, "b, 1.5, a, 1")

    def test_doesnt_restack_above_current_commit(self, scene):
        """Doesn't restack above current commit."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_commit("2.5", "2.5")

        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("1.5", "1.5")

        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["downstack", "restack"])

        scene.repo.checkout_branch("b")

        assert scene.repo.current_branch_name() == "b"
        expect_commits(scene.repo, "b, a, 1")

