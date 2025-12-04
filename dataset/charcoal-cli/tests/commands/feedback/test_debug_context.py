"""
Tests for feedback debug-context command.

Ported from: apps/cli/test/commands/feedback/debug_context.test.ts
"""

import os
import shutil

import pytest

from tests.lib.git_repo import GitRepo
from tests.lib.scenes import TrailingProdScene


class TestFeedbackDebugContext:
    """Tests for `gt feedback debug-context` command."""

    def test_can_create_debug_context(self, scene):
        """Can create debug-context."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")
        scene.repo.run_cli_command(["feedback", "debug-context"])

    def test_can_recreate_tmp_repo_based_on_debug_context(self, scene):
        """Can recreate a tmp repo based on debug context."""
        # Only run with TrailingProdScene (matching TypeScript test)
        if not isinstance(scene, TrailingProdScene):
            pytest.skip("Only runs with TrailingProdScene")

        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])

        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])

        context = scene.repo.run_cli_command_and_get_output(
            ["feedback", "debug-context"]
        )

        output_lines = scene.repo.run_cli_command_and_get_output(
            ["feedback", "debug-context", "--recreate", context]
        ).strip().split("\n")

        tmp_dir = output_lines[-1]

        new_repo = GitRepo(
            tmp_dir,
            work_dir=scene.repo.work_dir,
            run_cmd=scene.repo.run_cmd,
            existing_repo=True
        )
        new_repo.checkout_branch("b")
        assert new_repo.current_branch_name() == "b"

        new_repo.run_cli_command(["bd"])
        assert new_repo.current_branch_name() == "a"

        # Cleanup
        if os.path.exists(tmp_dir):
            shutil.rmtree(tmp_dir)

