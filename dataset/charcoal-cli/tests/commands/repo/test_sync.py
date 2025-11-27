"""
Tests for repo sync command.

Ported from: apps/cli/test/commands/repo/sync.test.ts

Note: The TypeScript tests use nock to mock HTTP requests. Since we're doing
black-box CLI testing, we set up the repo owner/name and rely on the CLI's
behavior when no PR info is available.
"""

import os

import pytest

from tests.lib.assertions import expect_branches, expect_commits, fake_git_squash_and_merge


class TestRepoSync:
    """Tests for `gt repo sync` command."""

    @pytest.fixture(autouse=True)
    def setup_repo_config(self, scene):
        """Set up repo owner and name for sync tests."""
        scene.repo.run_cli_command(["repo", "owner", "-s", "integration_test"])
        scene.repo.run_cli_command(["repo", "name", "-s", "integration-test-repo"])

    def test_can_delete_single_merged_branch(self, scene):
        """Can delete a single merged branch."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        expect_branches(scene.repo, "a, main")

        fake_git_squash_and_merge(scene.repo, "a", "squash")
        scene.repo.run_cli_command(["repo", "owner"])
        scene.repo.run_cli_command(["repo", "sync", "-f", "--no-pull"])

        expect_branches(scene.repo, "main")

    def test_can_noop_sync_if_no_stacks(self, scene):
        """Can noop sync if there are no stacks."""
        # Should not throw
        scene.repo.run_cli_command(["repo", "sync", "-f", "--no-pull"])

    def test_can_delete_foundation_of_double_stack_and_restack(self, scene):
        """Can delete the foundation of a double stack and restack it."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("3", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        expect_branches(scene.repo, "a, b, main")

        fake_git_squash_and_merge(scene.repo, "a", "squash")
        scene.repo.run_cli_command(["repo", "sync", "-f", "--no-pull", "--restack"])

        expect_branches(scene.repo, "b, main")
        expect_commits(scene.repo, "squash, 1")

        scene.repo.checkout_branch("b")
        expect_commits(scene.repo, "b, squash, 1")

    def test_can_delete_two_branches_off_three_stack(self, scene):
        """Can delete two branches off a three-stack."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("3", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("4", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        expect_branches(scene.repo, "a, b, c, main")

        fake_git_squash_and_merge(scene.repo, "a", "squash_a")
        fake_git_squash_and_merge(scene.repo, "b", "squash_b")
        scene.repo.run_cli_command(["repo", "sync", "-f", "--no-pull"])

        expect_branches(scene.repo, "c, main")
        expect_commits(scene.repo, "squash_b, squash_a, 1")

    def test_can_delete_two_branches_syncing_inbetween_off_three_stack(self, scene):
        """Can delete two branches, while syncing inbetween, off a three-stack."""
        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("3", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.create_change("4", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c"])

        expect_branches(scene.repo, "a, b, c, main")

        fake_git_squash_and_merge(scene.repo, "a", "squash_a")
        scene.repo.run_cli_command(["repo", "sync", "-f", "--no-pull"])
        fake_git_squash_and_merge(scene.repo, "b", "squash_b")
        scene.repo.run_cli_command(["repo", "sync", "-f", "--no-pull"])

        expect_branches(scene.repo, "c, main")
        expect_commits(scene.repo, "squash_b, squash_a, 1")

        # Check metadata
        metadata_dir = os.path.join(scene.repo.dir, ".git", "refs", "branch-metadata")
        if os.path.exists(metadata_dir):
            metadata = os.listdir(metadata_dir)
            assert "a" not in metadata
            assert "b" not in metadata
            assert "c" in metadata

