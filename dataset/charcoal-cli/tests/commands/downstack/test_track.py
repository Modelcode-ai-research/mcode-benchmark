"""
Tests for downstack track command.

Ported from: apps/cli/test/commands/downstack/track.test.ts
"""


class TestDownstackTrack:
    """Tests for `gt downstack track` command."""

    def test_can_force_track_series_of_3_branches(self, scene):
        """Can force track a series of 3 branches."""
        # Create our branch
        scene.repo.create_and_checkout_branch("a")
        scene.repo.create_change_and_commit("a", "a")
        scene.repo.create_and_checkout_branch("b")
        scene.repo.create_change_and_commit("b", "b")
        scene.repo.create_and_checkout_branch("c")
        scene.repo.create_change_and_commit("c", "c")

        scene.repo.run_cli_command(["downstack", "track", "-f"])

        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "b"

        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "a"

        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "main"

    def test_can_force_track_series_of_3_branches_from_main(self, scene):
        """Can force track a series of 3 branches from main."""
        # Create our branch
        scene.repo.create_and_checkout_branch("a")
        scene.repo.create_change_and_commit("a", "a")
        scene.repo.create_and_checkout_branch("b")
        scene.repo.create_change_and_commit("b", "b")
        scene.repo.create_and_checkout_branch("c")
        scene.repo.create_change_and_commit("c", "c")
        scene.repo.checkout_branch("main")

        scene.repo.run_cli_command(["downstack", "track", "-f", "c"])

        scene.repo.run_cli_command(["branch", "up"])
        assert scene.repo.current_branch_name() == "a"

        scene.repo.run_cli_command(["branch", "up"])
        assert scene.repo.current_branch_name() == "b"

        scene.repo.run_cli_command(["branch", "up"])
        assert scene.repo.current_branch_name() == "c"

