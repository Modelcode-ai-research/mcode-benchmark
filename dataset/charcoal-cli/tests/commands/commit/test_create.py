"""
Tests for commit create command.

Ported from: apps/cli/test/commands/commit/create.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestCommitCreate:
    """Tests for `gt commit create` command."""

    def test_can_create_a_commit(self, scene):
        """Can create a commit."""
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["commit", "create", "-m", "2"])

        assert scene.repo.current_branch_name() == "a"
        expect_commits(scene.repo, "2, 1")

    def test_can_create_commit_with_multi_word_message(self, scene):
        """Can create a commit with a multi-word commit message."""
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["commit", "create", "-m", "a b c"])

        assert scene.repo.current_branch_name() == "a"
        expect_commits(scene.repo, "a b c")

    def test_fails_to_create_commit_without_staged_changes(self, scene):
        """Fails to create a commit if there are no staged changes."""
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["commit", "create", "-m", "a"])

    def test_automatically_restacks_upwards(self, scene):
        """Automatically restacks upwards."""
        scene.repo.create_change("2", "2")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])

        scene.repo.create_change("3", "3")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])

        scene.repo.checkout_branch("a")
        scene.repo.create_change("2.5", "2.5")
        scene.repo.run_cli_command(["commit", "create", "-m", "2.5"])

        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "3, 2.5, 2, 1")

