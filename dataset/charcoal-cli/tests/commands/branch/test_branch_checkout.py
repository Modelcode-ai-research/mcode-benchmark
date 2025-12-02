"""
Tests for branch checkout command.

Ported from: apps/cli/test/commands/branch/branch_checkout.test.ts
"""

import pytest


class TestBranchCheckout:
    """Tests for `gt branch checkout` command."""

    def test_can_checkout_a_branch(self, scene):
        """Can checkout a branch."""
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        scene.repo.checkout_branch("main")
        scene.repo.run_cli_command(["branch", "checkout", "a"])

        assert scene.repo.current_branch_name() == "a"

