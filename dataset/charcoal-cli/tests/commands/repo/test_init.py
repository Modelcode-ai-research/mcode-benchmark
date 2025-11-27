"""
Tests for repo init command.

Ported from: apps/cli/test/commands/repo/init.test.ts
"""

import json
import os

import pytest

from tests.lib.scenes import TrailingProdScene


class TestRepoInit:
    """Tests for `gt repo init` command."""

    def test_can_run_repo_init(self, scene):
        """Can run repo init."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")

        repo_config_path = os.path.join(scene.repo.dir, ".git", ".graphite_repo_config")
        os.remove(repo_config_path)
        scene.repo.run_cli_command(["repo", "init", "--trunk", "main"])
        with open(repo_config_path) as f:
            saved_config = json.load(f)
        assert saved_config["trunk"] == "main"

    def test_falls_back_to_main_if_nonexistent_branch_passed(self, scene):
        """Falls back to main if non-existent branch is passed in."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")

        repo_config_path = os.path.join(scene.repo.dir, ".git", ".graphite_repo_config")
        scene.repo.run_cli_command(
            ["repo", "init", "--trunk", "random", "--no-interactive"]
        )
        with open(repo_config_path) as f:
            saved_config = json.load(f)
        assert saved_config["trunk"] == "main"

    def test_cannot_set_invalid_trunk_if_trunk_cannot_be_inferred(self, scene):
        """Cannot set an invalid trunk if trunk cannot be inferred."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")

        scene.repo.run_git_command(["branch", "-m", "main2"])
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(
                ["repo", "init", "--trunk", "random", "--no-interactive"]
            )

