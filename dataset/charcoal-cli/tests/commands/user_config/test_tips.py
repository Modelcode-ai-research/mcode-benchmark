"""
Tests for user tips command.

Ported from: apps/cli/test/commands/user_config/tips.test.ts
"""

import pytest

from tests.lib.scenes import BasicScene


class TestUserTips:
    """Tests for `gt user tips` command."""

    def test_can_enable_tips(self, scene):
        """Sanity check - can enable tips."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        # Should not throw
        scene.repo.run_cli_command(["user", "tips", "--enable"])
        assert scene.repo.run_cli_command_and_get_output(["user", "tips"]) == "tips enabled"

    def test_can_disable_tips(self, scene):
        """Sanity check - can disable tips."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        # Should not throw
        scene.repo.run_cli_command(["user", "tips", "--disable"])
        assert scene.repo.run_cli_command_and_get_output(["user", "tips"]) == "tips disabled"

