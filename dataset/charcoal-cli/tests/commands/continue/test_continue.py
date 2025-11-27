"""
Tests for continue command.

Ported from: apps/cli/test/commands/continue/continue.test.ts
"""

import pytest


class TestContinue:
    """Tests for `gt continue` command."""

    @pytest.fixture(autouse=True)
    def setup_branches(self, scene):
        """Set up branches for continue tests."""
        scene.repo.create_and_checkout_branch("a")
        scene.repo.track_branch("a", "main")
        scene.repo.create_change_and_commit("a1")

        scene.repo.create_and_checkout_branch("b")
        scene.repo.track_branch("b", "a")
        scene.repo.create_change_and_commit("b1")

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_commit("a2")

    def test_will_error_while_not_during_rebase(self, scene):
        """Will error when not during a rebase."""
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])


class TestContinueDuringGitRebase:
    """Tests for continue during a git initiated rebase."""

    @pytest.fixture(autouse=True)
    def setup_git_rebase(self, scene):
        """Set up git rebase scenario."""
        scene.repo.create_and_checkout_branch("a")
        scene.repo.track_branch("a", "main")
        scene.repo.create_change_and_commit("a1")

        scene.repo.create_and_checkout_branch("b")
        scene.repo.track_branch("b", "a")
        scene.repo.create_change_and_commit("b1")

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_commit("a2")

        scene.repo.checkout_branch("b")
        scene.repo.run_git_command(["rebase", "a"])

    def test_stops_during_rebase(self, scene):
        """Stops during a rebase."""
        assert scene.repo.rebase_in_progress() is True

    def test_will_not_continue(self, scene):
        """Will not continue during git initiated rebase."""
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])

    def test_will_not_continue_after_resolving_conflict(self, scene):
        """Will not continue after resolving conflict in git initiated rebase."""
        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])


class TestContinueDuringGraphiteRebase:
    """Tests for continue during a Graphite initiated rebase."""

    @pytest.fixture(autouse=True)
    def setup_graphite_rebase(self, scene):
        """Set up Graphite rebase scenario."""
        scene.repo.create_and_checkout_branch("a")
        scene.repo.track_branch("a", "main")
        scene.repo.create_change_and_commit("a1")

        scene.repo.create_and_checkout_branch("b")
        scene.repo.track_branch("b", "a")
        scene.repo.create_change_and_commit("b1")

        scene.repo.checkout_branch("a")
        scene.repo.create_change_and_commit("a2")

        scene.repo.checkout_branch("b")
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["stack", "restack"])

    def test_stops_during_rebase_conflict(self, scene):
        """Stops during a rebase conflict."""
        assert scene.repo.rebase_in_progress() is True

    def test_will_not_continue_without_resolving_conflict(self, scene):
        """Will not continue without resolving conflict."""
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])

    def test_lands_on_restacked_branch_after_resolving_and_continuing(self, scene):
        """Lands on the restacked branch after resolving conflict and continuing."""
        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])
        assert scene.repo.current_branch_name() == "b"

    def test_no_longer_in_rebase_after_resolving_and_continuing(self, scene):
        """No longer is in a rebase after resolving conflict and continuing."""
        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])
        assert scene.repo.rebase_in_progress() is False

