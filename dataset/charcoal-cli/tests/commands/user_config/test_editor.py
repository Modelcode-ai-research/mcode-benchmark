"""
Tests for user editor command.

Ported from: apps/cli/test/commands/user_config/editor.test.ts
"""

import os

import pytest

from tests.lib.scenes import BasicScene


class TestUserEditor:
    """Tests for `gt user editor` command."""

    def test_can_check_editor(self, scene):
        """Sanity check - can check editor."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        # Should not throw
        scene.repo.run_cli_command(["user", "editor"])

    def test_can_set_editor(self, scene):
        """Sanity check - can set editor."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        output = scene.repo.run_cli_command_and_get_output(
            ["user", "editor", "--set", "vim"]
        )
        assert output == "Editor set to vim"
        assert scene.repo.run_cli_command_and_get_output(["user", "editor"]) == "vim"

    def test_can_unset_editor(self, scene):
        """Sanity check - can unset editor."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        os.environ["TEST_GIT_EDITOR"] = "vi"
        output = scene.repo.run_cli_command_and_get_output(["user", "editor", "--unset"])
        assert output == "Editor preference erased. Defaulting to your git editor (currently vi)"

