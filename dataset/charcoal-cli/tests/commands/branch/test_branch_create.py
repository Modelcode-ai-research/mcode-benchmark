"""
Tests for `gt branch create` command.

Ported from: apps/cli/test/commands/branch/branch_create.test.ts
"""

import pytest

from tests.lib.assertions import expect_commits


class TestBranchCreate:
    """
    Tests for branch create command.
    
    Original TypeScript:
        for (const scene of allScenes) {
          describe(`(${scene}): branch create`, function () {
            ...
          });
        }
    """

    def test_can_run_branch_create(self, scene):
        """
        Can run branch create.
        
        Original:
            it('Can run branch create', () => {
              scene.repo.runCliCommand([`branch`, `create`, `a`, `-m`, `a`]);
              expect(scene.repo.currentBranchName()).to.equal('a');
              scene.repo.createChangeAndCommit('2', '2');
              scene.repo.runCliCommand(['branch', 'down']);
              expect(scene.repo.currentBranchName()).to.equal('main');
            });
        """
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        assert scene.repo.current_branch_name() == "a"
        
        scene.repo.create_change_and_commit("2", "2")
        
        scene.repo.run_cli_command(["branch", "down"])
        assert scene.repo.current_branch_name() == "main"

    def test_can_rollback_changes_on_failed_commit_hook(self, scene):
        """
        Can rollback changes on a failed commit hook.
        
        Original:
            it('Can rollback changes on a failed commit hook', () => {
              scene.repo.createPrecommitHook('exit 1');
              scene.repo.createChange('2');
              expect(() => {
                scene.repo.runCliCommand([`branch`, `create`, `a`, `-m`, `a`]);
              }).to.throw(Error);
              expect(scene.repo.currentBranchName()).to.equal('main');
            });
        """
        # Aggressive pre-commit hook that always fails
        scene.repo.create_precommit_hook("exit 1")
        scene.repo.create_change("2")
        
        with pytest.raises(RuntimeError):
            scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        
        assert scene.repo.current_branch_name() == "main"

    def test_can_create_branch_without_providing_name(self, scene):
        """
        Can create a branch without providing a name.
        
        Original:
            it('Can create a branch without providing a name', () => {
              scene.repo.createChange('2');
              scene.repo.runCliCommand([`branch`, `create`, `-m`, `feat(test): info.`]);
              expect(scene.repo.currentBranchName().includes('feat_test_info')).to.be.true;
              expectCommits(scene.repo, 'feat(test): info.');
            });
        """
        scene.repo.create_change("2")
        scene.repo.run_cli_command(["branch", "create", "-m", "feat(test): info."])
        
        assert "feat_test_info" in scene.repo.current_branch_name()
        expect_commits(scene.repo, "feat(test): info.")

    def test_can_create_branch_with_add_all_option(self, scene):
        """
        Can create a branch with add all option.
        
        Original:
            it('Can create a branch with add all option', () => {
              scene.repo.createChange('23', 'test', true);
              scene.repo.runCliCommand([`branch`, `create`, `test-branch`, `-m`, `add all`, `-a`]);
            });
        """
        scene.repo.create_change("23", "test", unstaged=True)
        scene.repo.run_cli_command([
            "branch", "create", "test-branch", "-m", "add all", "-a"
        ])

    def test_can_restack_its_parents_children(self, scene):
        """
        Can restack its parent's children.
        
        Original:
            it('Can restack its parents children', () => {
              scene.repo.createChange('a', 'a');
              scene.repo.runCliCommand([`branch`, `create`, `a`, `-m`, `a`]);
              scene.repo.createChange('b', 'b');
              scene.repo.runCliCommand([`branch`, `create`, `b`, `-m`, `b`]);
              scene.repo.runCliCommand(['bd']);
              scene.repo.createChange('c', 'c');
              scene.repo.runCliCommand([`branch`, `create`, `c`, `-m`, `c`, `--insert`]);
              expect(() => scene.repo.runCliCommand(['branch', 'up'])).not.to.throw();
              expectCommits(scene.repo, 'b, c, a');
            });
        """
        scene.repo.create_change("a", "a")
        scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
        
        scene.repo.create_change("b", "b")
        scene.repo.run_cli_command(["branch", "create", "b", "-m", "b"])
        scene.repo.run_cli_command(["bd"])  # branch down
        
        scene.repo.create_change("c", "c")
        scene.repo.run_cli_command(["branch", "create", "c", "-m", "c", "--insert"])
        
        # Should not raise
        scene.repo.run_cli_command(["branch", "up"])
        
        expect_commits(scene.repo, "b, c, a")

