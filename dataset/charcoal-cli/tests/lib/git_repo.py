"""
Git repository wrapper for testing CLI commands.

This is a Python port of apps/cli/src/lib/utils/git_repo.ts
"""

import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class CLIResult:
    """Result from running a CLI command."""
    stdout: str
    stderr: str
    returncode: int


class GitRepo:
    """
    A git repository wrapper for testing.

    Ported from: apps/cli/src/lib/utils/git_repo.ts
    """

    TEXT_FILE_NAME = "test.txt"

    def __init__(
        self,
        dir_path: str,
        work_dir: str,
        run_cmd: str,
        existing_repo: bool = False,
        repo_url: Optional[str] = None,
    ):
        self.dir = dir_path
        self.user_config_path = os.path.join(dir_path, ".git", ".graphite_user_config")

        # CLI configuration
        self._work_dir = work_dir
        self._run_cmd = run_cmd

        if existing_repo:
            return

        if repo_url:
            subprocess.run(["git", "clone", repo_url, dir_path], check=True)
        else:
            subprocess.run(["git", "init", dir_path, "-b", "main"], check=True)

    @property
    def work_dir(self) -> str:
        """Get the CLI working directory."""
        return self._work_dir

    @property
    def run_cmd(self) -> str:
        """Get the CLI run command."""
        return self._run_cmd
    
    def run_git_command(self, args: list[str]) -> None:
        """Run a git command in the repo directory."""
        debug = os.environ.get("DEBUG")
        subprocess.run(
            ["git"] + args,
            cwd=self.dir,
            capture_output=not debug,
            check=False,
        )
    
    def run_git_command_and_get_output(self, args: list[str]) -> str:
        """Run a git command and return its output."""
        result = subprocess.run(
            ["git"] + args,
            cwd=self.dir,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()
    
    def run_cli_command(self, command: list[str], cwd: Optional[str] = None) -> None:
        """
        Run a CLI command and raise an error if it fails.
        
        Ported from: runCliCommand in git_repo.ts
        """
        result = self._run_cli(command, cwd)
        if result.returncode != 0:
            raise RuntimeError(
                f"CLI command failed: {command}\n"
                f"stdout: {result.stdout}\n"
                f"stderr: {result.stderr}"
            )
    
    def run_cli_command_and_get_output(self, command: list[str]) -> str:
        """Run a CLI command and return its stdout."""
        result = self._run_cli(command)
        return result.stdout.strip()
    
    def _run_cli(self, command: list[str], cwd: Optional[str] = None) -> CLIResult:
        """Internal method to run CLI commands."""
        import shlex

        debug = os.environ.get("DEBUG")
        env = {
            **os.environ,
            "GRAPHITE_USER_CONFIG_PATH": self.user_config_path,
            "GRAPHITE_DISABLE_TELEMETRY": "1",
            "GRAPHITE_DISABLE_UPGRADE_PROMPT": "1",
            "GRAPHITE_DISABLE_SURVEY": "1",
        }
        # Remove GRAPHITE_PROFILE if set
        env.pop("GRAPHITE_PROFILE", None)

        # Parse run_cmd and convert to absolute path if needed
        # run_cmd is relative to work_dir (e.g., "node apps/cli/dist/src/index.js")
        # but we run the CLI from the git repo directory (self.dir)
        cmd_parts = shlex.split(self._run_cmd)

        # Make the script/binary path absolute relative to work_dir
        if len(cmd_parts) > 0:
            # If first part is an interpreter (node, python3), make second part absolute
            if cmd_parts[0] in ("node", "python", "python3"):
                if len(cmd_parts) > 1 and not cmd_parts[1].startswith("/"):
                    cmd_parts[1] = os.path.join(self._work_dir, cmd_parts[1])
            # Otherwise make first part absolute if it's a relative path
            elif not cmd_parts[0].startswith("/") and not cmd_parts[0].startswith("./"):
                cmd_parts[0] = os.path.join(self._work_dir, cmd_parts[0])
            elif cmd_parts[0].startswith("./"):
                cmd_parts[0] = os.path.join(self._work_dir, cmd_parts[0][2:])

        cmd = cmd_parts + command

        try:
            result = subprocess.run(
                cmd,
                cwd=cwd or self.dir,  # Run from git repo directory, not work_dir
                capture_output=True,
                text=True,
                env=env,
                timeout=300,  # 5 minute timeout
            )
        except subprocess.TimeoutExpired:
            return CLIResult(stdout="", stderr="TIMEOUT", returncode=-1)

        if debug:
            print(f"CLI command: {cmd}")
            print(f"stdout: {result.stdout}")
            print(f"stderr: {result.stderr}")

        return CLIResult(
            stdout=result.stdout,
            stderr=result.stderr,
            returncode=result.returncode,
        )
    
    def create_change(
        self, 
        text_value: str, 
        prefix: Optional[str] = None, 
        unstaged: bool = False
    ) -> None:
        """Create a file change in the repo."""
        filename = f"{prefix}_{self.TEXT_FILE_NAME}" if prefix else self.TEXT_FILE_NAME
        file_path = os.path.join(self.dir, filename)
        
        with open(file_path, "w") as f:
            f.write(text_value)
        
        if not unstaged:
            self.run_git_command(["add", file_path])
    
    def create_change_and_commit(self, text_value: str, prefix: Optional[str] = None) -> None:
        """Create a file change and commit it."""
        self.create_change(text_value, prefix)
        self.run_git_command(["add", "."])
        self.run_git_command(["commit", "-m", text_value])
    
    def create_change_and_amend(self, text_value: str, prefix: Optional[str] = None) -> None:
        """Create a file change and amend the last commit."""
        self.create_change(text_value, prefix)
        self.run_git_command(["add", "."])
        self.run_git_command(["commit", "--amend", "--no-edit"])
    
    def delete_branch(self, name: str) -> None:
        """Delete a branch."""
        self.run_git_command(["branch", "-D", name])
    
    def create_precommit_hook(self, contents: str) -> None:
        """Create a pre-commit hook with the given contents."""
        hooks_dir = os.path.join(self.dir, ".git", "hooks")
        os.makedirs(hooks_dir, exist_ok=True)
        hook_path = os.path.join(hooks_dir, "pre-commit")
        with open(hook_path, "w") as f:
            f.write(contents)
        os.chmod(hook_path, 0o755)

    def create_and_checkout_branch(self, name: str) -> None:
        """Create and checkout a new branch."""
        self.run_git_command(["checkout", "-b", name])

    def checkout_branch(self, name: str) -> None:
        """Checkout an existing branch."""
        self.run_git_command(["checkout", name])

    def rebase_in_progress(self) -> bool:
        """Check if a rebase is in progress."""
        return os.path.exists(os.path.join(self.dir, ".git", "rebase-merge"))

    def resolve_merge_conflicts(self) -> None:
        """Resolve merge conflicts by accepting theirs."""
        self.run_git_command(["checkout", "--theirs", "."])

    def mark_merge_conflicts_as_resolved(self) -> None:
        """Mark merge conflicts as resolved."""
        self.run_git_command(["add", "."])

    def current_branch_name(self) -> str:
        """Get the current branch name."""
        return self.run_git_command_and_get_output(["branch", "--show-current"])

    def get_ref(self, ref_name: str) -> str:
        """Get the SHA of a ref."""
        return self.run_git_command_and_get_output(["show-ref", "-s", ref_name])

    def list_current_branch_commit_messages(self) -> list[str]:
        """List commit messages on the current branch."""
        output = self.run_git_command_and_get_output(["log", "--oneline", "--format=%B"])
        return [line for line in output.split("\n") if line]

    def merge_branch(self, branch: str, merge_in: str) -> None:
        """Merge a branch into another."""
        self.checkout_branch(branch)
        self.run_git_command(["merge", merge_in])

    def track_branch(self, branch: str, parent_branch: Optional[str] = None) -> None:
        """Track a branch with charcoal."""
        cmd = ["branch", "track"]
        if parent_branch:
            cmd.extend(["--parent", parent_branch])
        cmd.append(branch)
        self.run_cli_command(cmd)

