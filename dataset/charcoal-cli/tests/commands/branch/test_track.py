"""
Tests for branch track command.

Ported from: apps/cli/test/commands/branch/track.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestBranchTrack:
    """Tests for `gt branch track` command."""

    def test_can_track_and_restack_current_branch_if_previously_untracked(self, scene):
        """Can track and restack the current branch if previously untracked."""
        # Create our dangling branch
        scene.repo.create_and_checkout_branch("a")
        scene.repo.create_change_and_commit("a1", "a1")
        scene.repo.create_change_and_commit("a2", "a2")
        scene.repo.create_change_and_commit("a3", "a3")

        # Move main forward
        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("b", "b")

        # we should be able to track the dangling branch 'a' while it's checked out
        scene.repo.checkout_branch("a")
        scene.repo.run_cli_command(["branch", "track", "-p", "main"])

        expect_commits(scene.repo, "a3, a2, a1, 1")

        scene.repo.run_cli_command(["branch", "restack"])

        expect_commits(scene.repo, "a3, a2, a1, b, 1")

        # Prove that we have meta now.
        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "main"

    def test_can_track_branch_then_insert_branch_before_and_track_both(self, scene):
        """Can track a branch, and then insert a branch before and track both as a stack."""
        # Create our branch
        scene.repo.create_and_checkout_branch("b")
        scene.repo.create_change_and_commit("a", "a")
        scene.repo.create_change_and_commit("b", "b")

        scene.repo.run_cli_command(["branch", "track", "-p", "main"])

        expect_commits(scene.repo, "b, a, 1")

        # Prove that we have meta now.
        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "main"

        scene.repo.run_git_command(["branch", "a", "b~"])
        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["branch", "track", "-p", "main"])

        expect_commits(scene.repo, "a, 1")

        # Prove that we have meta now.
        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "main"

        scene.repo.checkout_branch("b")

        scene.repo.run_cli_command(["branch", "track", "-p", "a"])

        expect_commits(scene.repo, "b, a, 1")

        # Prove that meta is correctly updated.
        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "a"

    def test_needs_rebase_to_track_branch_with_amended_parent(self, scene):
        """Needs a rebase to track a branch that is created and whose parent is amended."""
        # Create our branch
        scene.repo.create_and_checkout_branch("a")
        scene.repo.create_change_and_commit("a", "a")
        scene.repo.create_and_checkout_branch("b")
        scene.repo.create_change_and_commit("b", "b")
        expect_commits(scene.repo, "b, a, 1")

        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["branch", "track", "-p", "main"])

        scene.repo.create_change_and_amend("a1", "a1")
        scene.repo.checkout_branch("b")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "track", "-p", "a"])

        scene.repo.run_git_command(["rebase", "a"])

        scene.repo.run_cli_command(["branch", "track", "-p", "a"])

        expect_commits(scene.repo, "b, a, 1")

        # Prove that we have meta now.
        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "a"

    def test_tracks_most_recent_ancestor_when_force_passed(self, scene):
        """Tracks the most recent ancestor when `--force` is passed in."""
        # Create our branch
        scene.repo.create_and_checkout_branch("a")
        scene.repo.create_change_and_commit("a", "a")
        expect_commits(scene.repo, "a, 1")

        scene.repo.checkout_branch("a")

        scene.repo.run_cli_command(["branch", "track", "-f"])

        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "main"

        scene.repo.run_cli_command(["branch", "up"])
        scene.repo.create_and_checkout_branch("b")
        scene.repo.create_change_and_commit("b", "b")
        expect_commits(scene.repo, "b, a, 1")

        scene.repo.run_cli_command(["branch", "track", "-f"])

        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "a"

