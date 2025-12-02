#!/usr/bin/env python3
"""
Charcoal CLI - A command line tool for working with stacked changes.

This is a Python translation of the TypeScript/Node.js Graphite CLI tool.
"""

import sys
import os
import json
import subprocess
import click
from pathlib import Path
from typing import Optional

# Version
VERSION = "0.2.4"

# ============================================================================
# INFRASTRUCTURE: Global Options & Context
# ============================================================================

class Context:
    """Global context object to pass arguments between commands."""
    def __init__(self):
        self.interactive: bool = True
        self.quiet: bool = False
        self.verify: bool = True
        self.debug: bool = False
        self.repo_root: Optional[str] = None
        self.graphite_config_path: Optional[str] = None

pass_context = click.make_pass_decorator(Context, ensure=True)


def global_options(f):
    """Decorator to add global options to all commands."""
    f = click.option(
        '--debug',
        is_flag=True,
        default=False,
        help='Display debug output.'
    )(f)
    f = click.option(
        '--verify/--no-verify',
        default=True,
        help='Run git hooks. Disable with --no-verify.'
    )(f)
    f = click.option(
        '-q', '--quiet',
        is_flag=True,
        default=False,
        help='Minimize output to the terminal.'
    )(f)
    f = click.option(
        '--interactive/--no-interactive',
        default=True,
        help='Prompt the user. Disable with --no-interactive.'
    )(f)
    return f


# Helper to update context with global options
def update_context_options(ctx, interactive, quiet, verify, debug):
    """Update context object with global options."""
    if hasattr(ctx, 'obj') and ctx.obj:
        ctx.obj.interactive = interactive
        ctx.obj.quiet = quiet
        ctx.obj.verify = verify
        ctx.obj.debug = debug


# ============================================================================
# INFRASTRUCTURE: Command Preprocessing (Shortcuts)
# ============================================================================

def preprocess_command_shortcuts(args):
    """
    Preprocess command shortcuts to expand them into full commands.

    Examples:
        'bd' -> ['b', 'd'] -> 'branch down'
        'bu' -> ['b', 'u'] -> 'branch up'
        'bco' -> ['b', 'co'] -> 'branch checkout'
        'dstr' -> ['ds', 'tr'] -> 'downstack track'

    Based on: apps/cli/src/lib/pre-yargs/preprocess_command.ts
    """
    if len(args) == 0:
        return args

    command = args[0]
    rest = args[1:]

    # Two-letter shortcuts (except 'ds', 'us')
    if len(command) == 2 and command not in ['ds', 'us']:
        return [command[0], command[1]] + rest

    # Three-letter shortcuts: bco, bdl, btr, but, brn, bsq, bsp, dpr
    if len(command) == 3 and command in ['bco', 'bdl', 'btr', 'but', 'brn', 'bsq', 'bsp', 'dpr']:
        return [command[0], command[1:]] + rest

    # Three-letter with two-letter noun prefix: ds*, us*
    if len(command) == 3 and command[:2] in ['ds', 'us']:
        return [command[:2], command[2]] + rest

    # Four-letter shortcuts: dstr
    if len(command) == 4 and command == 'dstr':
        return [command[:2], command[2:]] + rest

    return args


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def run_git_command(args, check=True):
    """Run a git command and return the result."""
    result = subprocess.run(
        ['git'] + args,
        capture_output=True,
        text=True
    )
    if check and result.returncode != 0:
        raise RuntimeError(f"Git command failed: {' '.join(args)}\n{result.stderr}")
    return result


def get_repo_root():
    """Get the repository root directory."""
    result = run_git_command(['rev-parse', '--show-toplevel'], check=False)
    if result.returncode != 0:
        raise RuntimeError("Not in a git repository")
    return result.stdout.strip()


def get_current_branch():
    """Get the current branch name."""
    result = run_git_command(['branch', '--show-current'])
    return result.stdout.strip()


# ============================================================================
# MAIN CLI GROUP
# ============================================================================

@click.group(
    context_settings=dict(help_option_names=['-h', '--help']),
    invoke_without_command=False
)
@global_options
@click.version_option(version=VERSION, prog_name='charcoal')
@click.pass_context
def cli(ctx, interactive, quiet, verify, debug):
    """Charcoal is a command line tool that makes working with stacked changes fast & intuitive.

    https://docs.graphite.dev/guides/graphite-cli
    """
    # Initialize context
    ctx.ensure_object(Context)
    update_context_options(ctx, interactive, quiet, verify, debug)

    # Set repo root if in a git repo
    try:
        ctx.obj.repo_root = get_repo_root()
        ctx.obj.graphite_config_path = os.path.join(ctx.obj.repo_root, '.git', '.graphite_repo_config')
    except:
        pass


# ============================================================================
# REPO COMMANDS
# ============================================================================

@cli.group(name='repo', invoke_without_command=False)
@click.pass_context
def repo(ctx):
    """Repository configuration. Run `gt repo --help` to learn more."""
    pass

cli.add_command(repo, name='r')


@repo.command(name='init')
@click.option('--trunk', help='Trunk branch name')
@click.option('--reset', is_flag=True, help='Reset configuration')
@global_options
@click.pass_context
def repo_init(ctx, interactive, quiet, verify, debug, trunk, reset):
    """Create or regenerate a `.graphite_repo_config` file."""
    update_context_options(ctx, interactive, quiet, verify, debug)

    try:
        repo_root = get_repo_root()
        config_path = os.path.join(repo_root, '.git', '.graphite_repo_config')

        # Determine trunk branch
        if not trunk:
            # Try to detect main/master
            result = run_git_command(['branch', '--list', 'main', 'master'], check=False)
            branches = result.stdout.strip().split('\n')
            branches = [b.strip().lstrip('* ') for b in branches if b.strip()]

            if 'main' in branches:
                trunk = 'main'
            elif 'master' in branches:
                trunk = 'master'
            else:
                # Use current branch
                trunk = get_current_branch()

        # Create config
        config = {
            'trunk': trunk,
            'branches': {}
        }

        # Write config file
        os.makedirs(os.path.dirname(config_path), exist_ok=True)
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)

        if not ctx.obj.quiet:
            click.echo(f"Initialized Charcoal with trunk branch: {trunk}")

    except Exception as e:
        raise RuntimeError(f"Failed to initialize repo: {e}")

repo.add_command(repo_init, name='i')


# ============================================================================
# BRANCH COMMANDS
# ============================================================================

@cli.group(name='branch', invoke_without_command=False)
@click.pass_context
def branch(ctx):
    """Commands that operate on your current branch. Run `gt branch --help` to learn more."""
    pass

cli.add_command(branch, name='b')


@branch.command(name='checkout')
@click.argument('branch_name', required=False)
@click.option('-u', '--show-untracked', is_flag=True, help='Show untracked branches')
@global_options
@click.pass_context
def branch_checkout(ctx, interactive, quiet, verify, debug, branch_name, show_untracked):
    """Switch to a branch (interactive if not specified)."""
    update_context_options(ctx, interactive, quiet, verify, debug)

    try:
        if not branch_name:
            raise RuntimeError("Interactive mode not implemented yet. Please provide branch name.")

        # Checkout the branch
        run_git_command(['checkout', branch_name])

        if not ctx.obj.quiet:
            click.echo(f"Switched to branch '{branch_name}'")

    except Exception as e:
        raise RuntimeError(f"Failed to checkout branch: {e}")

branch.add_command(branch_checkout, name='co')


@branch.command(name='create')
@click.argument('name', required=False)
@click.option('-m', '--message', help='Commit message')
@click.option('-a', '--all', is_flag=True, help='Stage all changes')
@click.option('-p', '--patch', is_flag=True, help='Interactively select changes')
@click.option('-i', '--insert', is_flag=True, help='Insert branch')
@global_options
@click.pass_context
def branch_create(ctx, interactive, quiet, verify, debug, name, message, all, patch, insert):
    """Create new branch stacked on current."""
    update_context_options(ctx, interactive, quiet, verify, debug)

    try:
        # Get current branch as parent
        parent_branch = get_current_branch()

        # Generate branch name if not provided
        if not name:
            if not message:
                raise RuntimeError("Branch name or commit message is required")
            # Generate branch name from message (simplified version)
            # feat(test): info -> feat_test_info
            import re
            name = re.sub(r'[^a-zA-Z0-9_]', '_', message.lower())
            name = re.sub(r'_+', '_', name).strip('_')[:50]

        # Stage changes if -a flag
        if all:
            run_git_command(['add', '-A'])

        # Create and checkout new branch
        run_git_command(['checkout', '-b', name])

        # Commit if there's a message
        if message:
            # Check if there are staged changes
            status_result = run_git_command(['status', '--porcelain'], check=False)
            has_changes = bool(status_result.stdout.strip())

            if has_changes:
                git_args = ['commit', '-m', message]
                if not verify:
                    git_args.append('--no-verify')

                # Try to commit - if it fails (e.g., pre-commit hook), cleanup
                try:
                    run_git_command(git_args)
                except RuntimeError as e:
                    # Rollback: delete the new branch and go back to parent
                    run_git_command(['checkout', parent_branch], check=False)
                    run_git_command(['branch', '-D', name], check=False)
                    raise RuntimeError(f"Commit failed: {e}")

        if not quiet:
            click.echo(f"Created branch '{name}'")

    except Exception as e:
        raise RuntimeError(f"Failed to create branch: {e}")

branch.add_command(branch_create, name='c')


@branch.command(name='delete')
@click.argument('name', required=False)
@click.option('-f', '--force', is_flag=True, help='Force delete')
def branch_delete(ctx, name, force):
    """Delete a branch and metadata."""
    click.echo(f"branch delete: name={name}, force={force}")

branch.add_command(branch_delete, name='dl')


@branch.command(name='rename')
@click.option('-n', '--new-name', required=True, help='New branch name')
def branch_rename(ctx, new_name):
    """Rename current branch."""
    click.echo(f"branch rename: new_name={new_name}")


@branch.command(name='track')
@click.argument('branch_name', required=False)
@click.option('-p', '--parent', help='Parent branch')
@click.option('-f', '--force', is_flag=True, help='Force track')
def branch_track(ctx, branch_name, parent, force):
    """Start tracking branch with parent."""
    click.echo(f"branch track: branch={branch_name}, parent={parent}, force={force}")

branch.add_command(branch_track, name='tr')


@branch.command(name='untrack')
def branch_untrack(ctx):
    """Stop tracking current branch."""
    click.echo("branch untrack")


@branch.command(name='fold')
@click.option('-k', '--keep', is_flag=True, help='Keep current branch name')
def branch_fold(ctx, keep):
    """Fold branch changes into parent."""
    click.echo(f"branch fold: keep={keep}")

branch.add_command(branch_fold, name='f')


@branch.command(name='split')
@click.option('-b', '--branch', help='Branch name')
def branch_split(ctx, branch):
    """Split current branch commits."""
    click.echo(f"branch split: branch={branch}")


@branch.command(name='squash')
def branch_squash(ctx):
    """Squash all commits in branch."""
    click.echo("branch squash")


@branch.command(name='edit')
def branch_edit(ctx):
    """Edit downstack branches."""
    click.echo("branch edit")


@branch.command(name='restack')
def branch_restack(ctx):
    """Ensure branch based on parent, rebase if needed."""
    click.echo("branch restack")

branch.add_command(branch_restack, name='r')


@branch.command(name='submit')
@click.option('-d', '--draft', is_flag=True, help='Mark PR as draft')
@click.option('-p', '--publish', is_flag=True, help='Publish PR')
@click.option('-e', '--edit', is_flag=True, help='Edit PR fields inline')
@click.option('-n', '--no-edit', is_flag=True, help="Don't edit PR fields")
@click.option('-r', '--reviewers', help='Comma-separated reviewer list')
@click.option('--dry-run', is_flag=True, help='Report PRs without executing')
@click.option('-c', '--confirm', is_flag=True, help='Ask for confirmation')
@click.option('-s', '--select', is_flag=True, help='Select which PRs to create/update')
@click.option('-u', '--update-only', is_flag=True, help='Only update existing PRs')
@click.option('-f', '--force', is_flag=True, help='Force push')
@click.option('--always', is_flag=True, help='Always push even if unchanged')
@click.option('--branch', 'branch_opt', help='Which branch to run from')
def branch_submit(ctx, draft, publish, edit, no_edit, reviewers, dry_run, confirm, select, update_only, force, always, branch_opt):
    """Force push and create/update PR."""
    click.echo(f"branch submit: draft={draft}, publish={publish}, edit={edit}, reviewers={reviewers}")

branch.add_command(branch_submit, name='s')


@branch.command(name='up')
@click.argument('steps', type=int, required=False, default=1)
@click.option('-n', '--steps', 'steps_opt', type=int, help='Number of steps')
def branch_up(ctx, steps, steps_opt):
    """Switch to child branch."""
    s = steps_opt if steps_opt is not None else steps
    click.echo(f"branch up: steps={s}")

branch.add_command(branch_up, name='u')


@branch.command(name='down')
@click.argument('steps', type=int, required=False, default=1)
@click.option('-n', '--steps', 'steps_opt', type=int, help='Number of steps')
@global_options
@click.pass_context
def branch_down(ctx, interactive, quiet, verify, debug, steps, steps_opt):
    """Switch to parent branch."""
    update_context_options(ctx, interactive, quiet, verify, debug)

    try:
        s = steps_opt if steps_opt is not None else steps

        # For simple implementation, get trunk from config or default to main
        trunk = 'main'
        repo_root = get_repo_root()
        config_path = os.path.join(repo_root, '.git', '.graphite_repo_config')

        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config = json.load(f)
                trunk = config.get('trunk', 'main')

        # For now, just go to trunk (simplified - proper implementation would track parent)
        current = get_current_branch()
        if current != trunk:
            run_git_command(['checkout', trunk])
            if not quiet:
                click.echo(f"Switched to '{trunk}'")
        else:
            if not quiet:
                click.echo(f"Already on trunk branch '{trunk}'")

    except Exception as e:
        raise RuntimeError(f"Failed to go down: {e}")

branch.add_command(branch_down, name='d')


@branch.command(name='bottom')
def branch_bottom(ctx):
    """Switch to bottom branch."""
    click.echo("branch bottom")


@branch.command(name='top')
def branch_top(ctx):
    """Switch to top branch."""
    click.echo("branch top")


@branch.command(name='info')
@click.option('-p', '--patch', is_flag=True, help='Show changes per commit')
@click.option('-d', '--diff', is_flag=True, help='Show diff vs parent')
@click.option('-b', '--body', is_flag=True, help='Show PR body')
def branch_info(ctx, patch, diff, body):
    """Display information about the current branch."""
    click.echo(f"branch info: patch={patch}, diff={diff}, body={body}")

branch.add_command(branch_info, name='i')


@branch.command(name='unbranch')
def branch_unbranch(ctx):
    """Convert branch to regular git branch."""
    click.echo("branch unbranch")


# ============================================================================
# OTHER COMMAND GROUPS (Stubs for now)
# ============================================================================

@cli.group(name='commit', invoke_without_command=False)
@click.pass_context
def commit(ctx):
    """Commands that operate on commits. Run `gt commit --help` to learn more."""
    pass

cli.add_command(commit, name='c')


@cli.group(name='stack', invoke_without_command=False)
@click.pass_context
def stack(ctx):
    """Commands that operate on your current stack. Run `gt stack --help` to learn more."""
    pass

cli.add_command(stack, name='s')


@cli.group(name='upstack', invoke_without_command=False)
@click.pass_context
def upstack(ctx):
    """Commands on branch and descendants. Run `gt upstack --help` to learn more."""
    pass

cli.add_command(upstack, name='us')


@cli.group(name='downstack', invoke_without_command=False)
@click.pass_context
def downstack(ctx):
    """Commands on branch and ancestors. Run `gt downstack --help` to learn more."""
    pass

cli.add_command(downstack, name='ds')


@cli.group(name='log', invoke_without_command=False)
@click.pass_context
def log(ctx):
    """Commands to log stacks. Run `gt log --help` to learn more."""
    pass

cli.add_command(log, name='l')


@cli.group(name='user', invoke_without_command=False)
@click.pass_context
def user(ctx):
    """User configuration settings. Run `gt user --help` to learn more."""
    pass

cli.add_command(user, name='u')


@cli.command(name='auth')
def auth(ctx):
    """GitHub authentication."""
    click.echo("auth")


@cli.command(name='continue')
def continue_cmd(ctx):
    """Resume halted commands."""
    click.echo("continue")

cli.add_command(continue_cmd, name='cont')


@cli.group(name='feedback', invoke_without_command=False)
@click.pass_context
def feedback(ctx):
    """User feedback commands. Run `gt feedback --help` to learn more."""
    pass


@cli.group(name='dev', invoke_without_command=False)
@click.pass_context
def dev(ctx):
    """Development/internal commands. Run `gt dev --help` to learn more."""
    pass


@cli.command(name='demo')
def demo(ctx):
    """Demo command (creates test repo)."""
    click.echo("demo")


@cli.command(name='completion')
def completion(ctx):
    """Shell completion generation."""
    click.echo("completion")


@cli.command(name='fish')
def fish(ctx):
    """Fish shell configuration."""
    click.echo("fish")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """Main entry point for the CLI."""
    try:
        # Preprocess command shortcuts
        args = sys.argv[1:]
        args = preprocess_command_shortcuts(args)

        # Run CLI with preprocessed args
        cli(args, obj=Context())
    except KeyboardInterrupt:
        click.echo("\nInterrupted", err=True)
        sys.exit(1)
    except Exception as e:
        if '--debug' in sys.argv:
            raise
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
