"""
Assertion helpers for testing.

Ported from: apps/cli/test/lib/utils/expect_*.ts
"""

import subprocess
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .git_repo import GitRepo


def expect_commits(repo: "GitRepo", commit_messages: str) -> None:
    """
    Assert that the current branch has the expected commit messages.
    
    Ported from: apps/cli/test/lib/utils/expect_commits.ts
    
    Args:
        repo: The git repository
        commit_messages: Comma-separated expected commit messages (most recent first)
    """
    expected = [msg.strip() for msg in commit_messages.split(",")]
    actual = repo.list_current_branch_commit_messages()[:len(expected)]
    
    assert actual == expected, (
        f"Expected commits: {expected}\n"
        f"Actual commits: {actual}"
    )


def expect_branches(repo: "GitRepo", sorted_branches: str) -> None:
    """
    Assert that the repository has exactly the expected branches.
    
    Ported from: apps/cli/test/lib/utils/expect_branches.ts
    
    Args:
        repo: The git repository
        sorted_branches: Comma-separated expected branch names (sorted)
    """
    result = subprocess.run(
        ["git", "-C", repo.dir, "for-each-ref", "refs/heads/", "--format=%(refname:short)"],
        capture_output=True,
        text=True,
    )
    
    actual_branches = sorted([
        b for b in result.stdout.strip().split("\n")
        if b and b not in ("prod", "x2")  # Scene-related branches to filter
    ])
    
    expected_branches = sorted([b.strip() for b in sorted_branches.split(",")])
    
    assert actual_branches == expected_branches, (
        f"Expected branches: {expected_branches}\n"
        f"Actual branches: {actual_branches}"
    )


def fake_git_squash_and_merge(
    repo: "GitRepo", 
    branch_name: str, 
    squashed_commit_message: str
) -> None:
    """
    Fake a GitHub squash-and-merge operation.
    
    Ported from: apps/cli/test/lib/utils/fake_squash_and_merge.ts
    
    Args:
        repo: The git repository
        branch_name: The branch to "merge"
        squashed_commit_message: The commit message for the squashed commit
    """
    # Create temp branch from the PR branch
    subprocess.run(
        ["git", "-C", repo.dir, "switch", "-q", "-c", "temp", branch_name],
        check=True,
    )
    
    # Rebase onto main
    subprocess.run(
        ["git", "-C", repo.dir, "rebase", "main", "-Xtheirs"],
        check=True,
    )
    
    # Squash all commits
    merge_base = subprocess.run(
        ["git", "-C", repo.dir, "merge-base", "HEAD", "main"],
        capture_output=True,
        text=True,
    ).stdout.strip()
    
    subprocess.run(
        ["git", "-C", repo.dir, "reset", "--soft", merge_base],
        check=True,
    )
    
    # Checkout main and commit
    repo.checkout_branch("main")
    subprocess.run(
        ["git", "-C", repo.dir, "commit", "-m", squashed_commit_message],
        check=True,
    )
    
    # Clean up temp branch
    subprocess.run(
        ["git", "-C", repo.dir, "branch", "-D", "temp"],
        check=True,
    )

