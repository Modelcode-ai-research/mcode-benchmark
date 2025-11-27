"""
Tests for stack restack continue command.

Ported from: apps/cli/test/commands/stack/restack_continue.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestStackRestackContinue:
    """Tests for `gt stack restack` continue functionality."""

    def test_can_abort_restack_with_merge_conflict(self, scene):
        """Can abort a restack with a merge conflict."""
        scene.repo.create_change("a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_amend("1")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["stack", "restack", "-q"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.run_git_command(["rebase", "--abort"])

        assert scene.repo.rebase_in_progress() is False
        # Note: We can't easily test scene.getContext().engine.currentBranchPrecondition
        # in black-box testing, but we can verify the branch state
        assert scene.repo.current_branch_name() == "b"

        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "b, a, 1")

    def test_can_continue_stack_restack_with_single_merge_conflict(self, scene):
        """Can continue a stack restack with single merge conflict."""
        scene.repo.create_change("a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_amend("1")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["stack", "restack", "-q"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        # Continue should finish the work that stack restack started, not only
        # completing the rebase but also re-checking out the original branch.
        assert scene.repo.current_branch_name() == "a"
        expect_commits(scene.repo, "a, 1")
        assert scene.repo.rebase_in_progress() is False

        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "b, a, 1")

    def test_can_run_continue_multiple_times_with_multiple_merge_conflicts(self, scene):
        """Can run continue multiple times on a stack restack with multiple merge conflicts."""
        scene.repo.create_change("a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_amend("a1")

        scene.repo.checkout_branch("b")
        scene.repo.create_change_and_amend("b1")

        scene.repo.checkout_branch("a")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["stack", "restack", "-q"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        # Note that even though multiple continues have been run, the original
        # context - that the original stack restack was kicked off at 'a' - should
        # not be lost.
        assert scene.repo.current_branch_name() == "a"
        assert scene.repo.rebase_in_progress() is False

        expect_commits(scene.repo, "a, 1")

        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "b, a, 1")

        scene.repo.checkout_branch("c")
        expect_commits(scene.repo, "c, b, a, 1")

