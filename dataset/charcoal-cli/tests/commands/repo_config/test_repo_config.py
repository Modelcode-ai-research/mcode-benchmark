"""
Tests for repo config command.

Ported from: apps/cli/test/commands/repo_config/repo_config.test.ts

Note: The TypeScript tests include 4 unit tests for getOwnerAndNameFromURL
(internal function). Only the CLI test is ported here.
"""

import os

import pytest

from tests.lib.scenes import BasicScene


class TestRepoConfig:
    """Tests for repo config commands."""

    def test_can_read_repo_config_from_subfolder(self, scene):
        """Can read the existing repo config when executing from a subfolder in the project."""
        # Only run with BasicScene (matching TypeScript test)
        if not isinstance(scene, BasicScene):
            pytest.skip("Only runs with BasicScene")

        # Should not throw
        scene.repo.run_cli_command(["ls"])

        # Create a subdirectory
        sub_dir = os.path.join(scene.dir, "tmpDir")
        os.makedirs(sub_dir)

        # Should not throw when running from subdirectory
        scene.repo.run_cli_command(["ls"], cwd=sub_dir)

