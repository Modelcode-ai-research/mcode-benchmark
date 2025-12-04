"""
Test scenes (fixtures) for setting up git repositories in known states.

Ported from: apps/cli/test/lib/scenes/
"""

import json
import os
import shutil
import subprocess
import tempfile
from abc import ABC, abstractmethod
from typing import Optional

from .git_repo import GitRepo


def cute_string(obj: dict) -> str:
    """JSON stringify with pretty printing. Ported from cute_string.ts"""
    return json.dumps(obj, indent=2)


class AbstractScene(ABC):
    """
    Abstract base class for test scenes.

    Ported from: apps/cli/test/lib/scenes/abstract_scene.ts
    """

    def __init__(self, work_dir: str, run_cmd: str):
        self.tmp_dir: Optional[str] = None
        self.dir: Optional[str] = None
        self.repo: Optional[GitRepo] = None
        self.old_dir: Optional[str] = None
        self._work_dir = work_dir
        self._run_cmd = run_cmd
    
    @abstractmethod
    def __str__(self) -> str:
        """Return the scene name for test output."""
        pass
    
    def setup(self) -> None:
        """Set up the test scene."""
        self.tmp_dir = tempfile.mkdtemp()
        self.dir = self.tmp_dir
        self.repo = GitRepo(self.dir, work_dir=self._work_dir, run_cmd=self._run_cmd)
        
        # Write repo config
        repo_config = {
            "trunk": "main",
            "isGithubIntegrationEnabled": False,
        }
        config_path = os.path.join(self.dir, ".git", ".graphite_repo_config")
        with open(config_path, "w") as f:
            f.write(cute_string(repo_config))
        
        # Write user config
        user_config_path = os.path.join(self.dir, ".git", ".graphite_user_config")
        with open(user_config_path, "w") as f:
            f.write(cute_string({"tips": False}))
        
        os.environ["GRAPHITE_USER_CONFIG_PATH"] = user_config_path
        os.environ["GRAPHITE_PROFILE"] = ""
        
        self.old_dir = os.getcwd()
        os.chdir(self.dir)
    
    def cleanup(self) -> None:
        """Clean up the test scene."""
        if self.old_dir:
            os.chdir(self.old_dir)
        
        if not os.environ.get("DEBUG") and self.tmp_dir:
            shutil.rmtree(self.tmp_dir, ignore_errors=True)


class BasicScene(AbstractScene):
    """
    A basic scene with just a single commit on main.
    
    Ported from: apps/cli/test/lib/scenes/basic_scene.ts
    """
    
    def __str__(self) -> str:
        return "BasicScene"
    
    def setup(self) -> None:
        super().setup()
        self.repo.create_change_and_commit("1", "1")


class TrailingProdScene(AbstractScene):
    """
    A more complex scene with multiple branches and a merge.
    
    Ported from: apps/cli/test/lib/scenes/trailing_prod_scene.ts
    """
    
    def __str__(self) -> str:
        return "TrailingProdScene"
    
    def setup(self) -> None:
        super().setup()
        
        self.repo.create_change_and_commit("0")
        self.repo.create_and_checkout_branch("prod")
        self.repo.create_change_and_commit("prod", "prod")
        
        self.repo.checkout_branch("main")
        self.repo.create_change_and_commit("0.5", "0.5")
        
        # Create a dangling branch to cause some chaos
        self.repo.create_and_checkout_branch("x1")
        self.repo.create_change_and_commit("x1", "x1")
        self.repo.create_and_checkout_branch("x2")
        self.repo.create_change_and_commit("x2", "x2")
        
        # Write metadata for x2 (parent: x1)
        # Note: This is implementation-specific and may need adjustment
        # for the Python implementation
        self._write_metadata_ref("x2", {"parentBranchName": "x1"})
        
        self.repo.delete_branch("x1")
        
        # Merge prod into current branch
        subprocess.run(
            ["git", "-C", self.dir, "merge", "prod"],
            capture_output=True,
        )
        
        self.repo.checkout_branch("main")
        self.repo.create_change_and_commit("1", "1")
        
        # Initialize repo
        self.repo.run_cli_command([
            "repo", "init", "--trunk", "main", "--no-interactive"
        ])
    
    def _write_metadata_ref(self, branch: str, metadata: dict) -> None:
        """Write metadata ref for a branch."""
        # This writes to refs/branch-metadata/{branch}
        # Format matches the TypeScript implementation
        metadata_json = json.dumps(metadata)
        subprocess.run(
            ["git", "-C", self.dir, "update-ref", 
             f"refs/branch-metadata/{branch}",
             subprocess.run(
                 ["git", "-C", self.dir, "hash-object", "-w", "--stdin"],
                 input=metadata_json.encode(),
                 capture_output=True,
             ).stdout.decode().strip()],
            capture_output=True,
        )


def get_all_scenes(work_dir: str, run_cmd: str) -> list[AbstractScene]:
    """
    Get all test scenes.

    Ported from: apps/cli/test/lib/scenes/all_scenes.ts
    """
    scenes = []
    if not os.environ.get("FAST"):
        scenes.append(BasicScene(work_dir, run_cmd))
    scenes.append(TrailingProdScene(work_dir, run_cmd))
    return scenes

