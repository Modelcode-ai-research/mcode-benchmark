"""
Tests for commit create continue command.

Ported from: apps/cli/test/commands/commit/create_continue.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestCommitCreateContinue:
    """Tests for `gt commit create` with continue."""

    def test_can_continue_commit_create_with_single_merge_conflict(self, scene):
        """Can continue a commit create with single merge conflict."""
        scene.repo.create_change("a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change("1")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["commit", "create", "-m", "c"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()

        # ensure that continue state is not affected by running another command
        scene.repo.run_cli_command(["log"])

        scene.repo.run_cli_command(["continue"])

        # Continue should finish the work that stack fix started, not only
        # completing the rebase but also re-checking out the original
        # branch.
        assert scene.repo.current_branch_name() == "a"
        expect_commits(scene.repo, "c, a, 1")
        assert scene.repo.rebase_in_progress() is False

        # Expect that the stack was also put back together.
        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "b, c, a")

    def test_can_run_continue_multiple_times_with_multiple_merge_conflicts(self, scene):
        """Can run continue multiple times on a commit create with multiple merge conflicts."""
        scene.repo.create_change("a", "1")
        scene.repo.create_change("a", "2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "1")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("c", "2")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change("1", "1")
        scene.repo.create_change("2", "2")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["commit", "create", "-m", "a12"])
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
        # context - that the original commit amend was kicked off at 'a' -
        # should not be lost.
        assert scene.repo.current_branch_name() == "a"
        expect_commits(scene.repo, "a12, a, 1")
        assert scene.repo.rebase_in_progress() is False

        scene.repo.checkout_branch("c")
        expect_commits(scene.repo, "c, b, a12, a")

