"""
Tests for downstack edit command.

Ported from: apps/cli/test/commands/downstack/edit.test.ts
"""

import os
import tempfile

import pytest

from tests.lib.assertions import expect_commits
from tests.lib.scenes import BasicScene


def create_stack_edits_input(dir_path: str, ordered_branches: list) -> str:
    """Create a file with branch names for downstack edit input."""
    contents = "\n".join(ordered_branches)
    file_path = os.path.join(dir_path, "edits.txt")
    with open(file_path, "w") as f:
        f.write(contents)
    return file_path


class TestDownstackEdit:
    """Tests for `gt downstack edit` command."""

    def test_can_make_noop_downstack_edit_without_conflict(self, scene):
        """Can make a no-op downstack edit without conflict or error."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])
        scene.repo.create_change("3", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])

        with tempfile.TemporaryDirectory() as dir_path:
            input_path = create_stack_edits_input(
                dir_path, ordered_branches=["b", "a"]
            )
            scene.repo.run_cli_command(["downstack", "edit", "--input", input_path])
            assert scene.repo.rebase_in_progress() is False

    def test_can_resolve_conflict_and_continue(self, scene):
        """Can resolve a conflict and continue."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        scene.repo.create_change("2", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "2"])
        scene.repo.create_change("3", "a")  # change the same file with a new value
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "3"])

        with tempfile.TemporaryDirectory() as dir_path:
            input_path = create_stack_edits_input(
                dir_path, ordered_branches=["a", "b"]  # reverse the order
            )
            with pytest.raises(RuntimeError):
                scene.repo.run_cli_command(["downstack", "edit", "--input", input_path])
            assert scene.repo.rebase_in_progress() is True

            scene.repo.resolve_merge_conflicts()
            scene.repo.mark_merge_conflicts_as_resolved()

            with pytest.raises(RuntimeError):
                scene.repo.run_cli_command(["continue"])
            assert scene.repo.rebase_in_progress() is True

            scene.repo.resolve_merge_conflicts()
            scene.repo.mark_merge_conflicts_as_resolved()
            scene.repo.run_cli_command(["continue"])
            expect_commits(scene.repo, "2, 3, 1")

