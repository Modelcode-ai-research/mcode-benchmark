"""
Tests for commit amend command.

Ported from: apps/cli/test/commands/commit/amend.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestCommitAmend:
    """Tests for `gt commit amend` command."""

    def test_can_amend_a_commit(self, scene):
        """Can amend a commit."""
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])
        expect_commits(scene.repo, "2, 1")

        scene.repo.run_cli_command(["commit", "amend", "-m", "3"])
        expect_commits(scene.repo, "3, 1")

    def test_can_amend_if_no_staged_changes(self, scene):
        """Can amend if there are no staged changes."""
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.run_cli_command(["commit", "amend", "-m", "b"])
        expect_commits(scene.repo, "b, 1")

    def test_automatically_restacks_upwards(self, scene):
        """Automatically restacks upwards."""
        scene.repo.create_change("2", "2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])

        scene.repo.create_change("3", "3")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])

        scene.repo.checkout_branch("a")
        scene.repo.run_cli_command(["commit", "amend", "-m", "2.5"])

        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "3, 2.5, 1")

    def test_restacks_correctly_with_merge_conflicts(self, scene):
        """Restacks correctly when there are merge conflicts."""
        lorem = (
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do "
            "eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim "
            "ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut "
            "aliquip ex ea commodo consequat. Duis aute irure dolor in "
            "reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla "
            "pariatur. Excepteur sint occaecat cupidatat non proident, sunt in "
            "culpa qui officia deserunt mollit anim id est laborum."
        )

        scene.repo.create_change(lorem)
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change(f"b\n{lorem}")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change(f"Hello world! {lorem}")
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["commit", "amend", "-m", "a1"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        scene.repo.checkout_branch("b")

        # Notably, the old commit that became a1 should *not* be in this list;
        # Graphite should have associated that a became a1 and made sure that
        # as we upstacked branch 'b' that commit 'a' was dropped.
        expect_commits(scene.repo, "b, a1, 1")

    def test_can_amend_with_multi_word_commit_message(self, scene):
        """Can amend a commit with a multi-word commit message."""
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.run_cli_command(["commit", "amend", "-m", "a b c"])
        expect_commits(scene.repo, "a b c")

    def test_can_amend_without_staged_changes(self, scene):
        """Can amend without staged changes."""
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        expect_commits(scene.repo, "a, 1")

        scene.repo.run_cli_command(["commit", "amend", "-m", "b"])
        expect_commits(scene.repo, "b, 1")

        scene.repo.run_cli_command(["commit", "amend", "-n"])
        expect_commits(scene.repo, "b, 1")

    def test_cannot_amend_empty_commit(self, scene):
        """Cannot amend an empty commit."""
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        assert scene.repo.current_branch_name() == "a"
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["commit", "amend", "-m", "b"])

