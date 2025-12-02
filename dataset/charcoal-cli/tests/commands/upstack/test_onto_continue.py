"""
Tests for upstack onto continue command.

Ported from: apps/cli/test/commands/upstack/onto_continue.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestUpstackOntoContinue:
    """Tests for `gt upstack onto` continue functionality."""

    def test_can_continue_upstack_onto_with_single_merge_conflict(self, scene):
        """Can continue an upstack onto with single merge conflict."""
        scene.repo.create_change("a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.checkout_branch("main")

        scene.repo.create_change("b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["upstack", "onto", "a"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        # Continue should finish the work that stack fix started, not only
        # completing the rebase but also re-checking out the original branch.
        assert scene.repo.current_branch_name() == "b"
        expect_commits(scene.repo, "b, a")
        assert scene.repo.rebase_in_progress() is False

    def test_can_run_continue_multiple_times_with_multiple_merge_conflicts(self, scene):
        """Can run continue multiple times on an upstack onto with multiple merge conflicts."""
        scene.repo.create_change("a", "1")
        scene.repo.create_change("a", "2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.checkout_branch("main")

        scene.repo.create_change("b", "1")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("c", "2")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        scene.repo.checkout_branch("b")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["upstack", "onto", "a"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        # Continue should finish the work that stack fix started, not only
        # completing the rebase but also re-checking out the original branch.
        assert scene.repo.current_branch_name() == "b"
        expect_commits(scene.repo, "b, a")
        assert scene.repo.rebase_in_progress() is False

        # Ensure that the upstack worked too (verify integrity of entire stack).
        scene.repo.checkout_branch("c")
        expect_commits(scene.repo, "c, b, a")

