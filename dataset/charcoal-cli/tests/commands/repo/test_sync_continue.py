"""
Tests for repo sync continue command.

Ported from: apps/cli/test/commands/repo/sync_continue.test.ts

Note: The TypeScript tests use nock to mock HTTP requests. Since we're doing
black-box CLI testing, we set up the repo owner/name and rely on the CLI's
behavior when no PR info is available.
"""

import pytest

from tests.lib.assertions import expect_branches, fake_git_squash_and_merge


class TestRepoSyncContinue:
    """Tests for `gt repo sync` continue functionality."""

    @pytest.fixture(autouse=True)
    def setup_repo_config(self, scene):
        """Set up repo owner and name for sync tests."""
        scene.repo.run_cli_command_and_get_output(
            ["repo", "owner", "-s", "integration_test"]
        )
        scene.repo.run_cli_command_and_get_output(
            ["repo", "name", "-s", "integration_test"]
        )

    def test_can_continue_repo_sync_with_one_merge_conflict(self, scene):
        """Can continue a repo sync with one merge conflict."""
        scene.repo.checkout_branch("main")
        scene.repo.create_change("a", "file_with_no_merge_conflict_a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change("b", "file_with_no_merge_conflict_b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("c", "file_with_merge_conflict")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change("d", "file_with_merge_conflict")
        scene.repo.run_cli_command(["branch", "create", "d", "-m", "d"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change("e", "file_with_no_merge_conflict_e")
        scene.repo.run_cli_command(["branch", "create", "e", "-m", "e"])

        expect_branches(scene.repo, "a, b, c, d, e, main")

        # Squashing all but branch (c) which will have a merge conflict when
        # it's rebased onto trunk.
        fake_git_squash_and_merge(scene.repo, "a", "squash")
        fake_git_squash_and_merge(scene.repo, "b", "squash")
        fake_git_squash_and_merge(scene.repo, "d", "squash")
        fake_git_squash_and_merge(scene.repo, "e", "squash")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(
                ["repo", "sync", "-f", "--no-pull", "--restack"]
            )
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        expect_branches(scene.repo, "c, main")

    def test_can_continue_repo_sync_with_multiple_merge_conflicts(self, scene):
        """Can continue a repo sync with multiple merge conflicts."""
        scene.repo.checkout_branch("main")
        scene.repo.create_change("a", "file_with_no_merge_conflict_a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change("b", "file_with_no_merge_conflict_b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("c", "file_with_merge_conflict_1")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        scene.repo.create_change("d", "file_with_merge_conflict_2")
        scene.repo.run_cli_command(["branch", "create", "d", "-m", "d"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change("e", "file_with_merge_conflict_1")
        scene.repo.run_cli_command(["branch", "create", "e", "-m", "e"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change("f", "file_with_merge_conflict_2")
        scene.repo.run_cli_command(["branch", "create", "f", "-m", "f"])

        expect_branches(scene.repo, "a, b, c, d, e, f, main")

        fake_git_squash_and_merge(scene.repo, "a", "squash")
        fake_git_squash_and_merge(scene.repo, "b", "squash")
        fake_git_squash_and_merge(scene.repo, "e", "squash")
        fake_git_squash_and_merge(scene.repo, "f", "squash")

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(
                ["repo", "sync", "-f", "--no-pull", "--restack"]
            )
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()

        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["continue"])
        assert scene.repo.rebase_in_progress() is True

        scene.repo.resolve_merge_conflicts()
        scene.repo.mark_merge_conflicts_as_resolved()
        scene.repo.run_cli_command(["continue"])

        expect_branches(scene.repo, "c, d, main")

