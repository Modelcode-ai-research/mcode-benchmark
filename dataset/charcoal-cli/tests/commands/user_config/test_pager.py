"""
Tests for user pager command.

Ported from: apps/cli/test/commands/user_config/pager.test.ts
"""

import os

import pytest

from tests.lib.scenes import BasicScene


class TestUserPager:
    """Tests for `gt user pager` command."""

    def test_can_check_pager(self, scene):
        """Sanity check - can check pager."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        # Should not throw
        scene.repo.run_cli_command(["user", "pager"])

    def test_can_set_pager(self, scene):
        """Sanity check - can set pager."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        output = scene.repo.run_cli_command_and_get_output(
            ["user", "pager", "--set", "less -FRX"]
        )
        assert output == "Pager set to less -FRX"
        assert scene.repo.run_cli_command_and_get_output(["user", "pager"]) == "less -FRX"

    def test_can_disable_pager(self, scene):
        """Sanity check - can disable pager."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        output = scene.repo.run_cli_command_and_get_output(["user", "pager", "--disable"])
        assert output == "Pager disabled"
        assert scene.repo.run_cli_command_and_get_output(["user", "pager"]) == "Pager is disabled"

    def test_can_unset_pager(self, scene):
        """Sanity check - can unset pager."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        os.environ["TEST_GT_PAGER"] = "less"
        output = scene.repo.run_cli_command_and_get_output(["user", "pager", "--unset"])
        assert output == "Pager preference erased. Defaulting to your git pager (currently less)"

