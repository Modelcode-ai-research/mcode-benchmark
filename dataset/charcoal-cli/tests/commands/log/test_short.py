"""
Tests for log short command.

Ported from: apps/cli/test/commands/log/short.test.ts
"""

import os
import subprocess

import pytest

from tests.lib.scenes import TrailingProdScene


class TestLogShort:
    """Tests for `gt log short` (ls) command."""

    def test_can_log_short(self, scene):
        """Can log short."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")
        scene.repo.run_cli_command(["ls"])

    def test_can_print_stacks_if_branch_parent_deleted(self, scene):
        """Can print stacks if a branch's parent has been deleted."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")
        # This is mostly an effort to recreate a messed-up repo state that created a bug for a user.
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        scene.repo.checkout_branch("main")
        scene.repo.create_change_and_commit("2", "2")
        scene.repo.checkout_branch("a")
        subprocess.run(
            ["git", "-C", scene.repo.dir, "rebase", "prod"],
            check=True,
            capture_output=True,
        )

        # b's now has no git-parents, but it's meta points to "a" which still exists but is not off main.
        scene.repo.run_cli_command(["ls"])

    def test_doesnt_error_when_creating_empty_branch(self, scene):
        """Doesn't error when creating an empty branch because of empty commits."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.checkout_branch("main")
        scene.repo.run_cli_command(["ls"])

    def test_works_if_branch_and_file_have_same_name(self, scene):
        """Works if branch and file have same name."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")
        text_file_name = "test.txt"
        scene.repo.run_cli_command(["branch", "create", text_file_name, "-m", "a"])

        # Creates a commit with contents "a" in file "test.txt"
        scene.repo.create_change_and_commit("a")
        assert os.path.exists(os.path.join(scene.repo.dir, text_file_name))

        scene.repo.checkout_branch(text_file_name)

        # gt log should work - using "test.txt" as a revision rather than a path
        scene.repo.run_cli_command(["log"])
        scene.repo.run_cli_command(["ls"])

