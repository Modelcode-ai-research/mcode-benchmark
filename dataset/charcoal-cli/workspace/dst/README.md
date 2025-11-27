# Charcoal CLI - Python Translation

This is a Python translation of the TypeScript/Node.js Charcoal (Graphite) CLI tool.

## Installation

```bash
cd dst
pip install -r requirements.txt
```

## Usage

The CLI can be executed directly:

```bash
python3 /workspace/dst/__main__.py [command] [args]
```

Or with the shorthand:

```bash
python3 /workspace/dst/__main__.py --help
```

## Command Structure

The CLI implements the same command hierarchy as the TypeScript version:

### Main Command Groups

- `branch` (alias: `b`) - Commands that operate on your current branch
- `commit` (alias: `c`) - Commands that operate on commits
- `stack` (alias: `s`) - Commands that operate on your current stack
- `upstack` (alias: `us`) - Commands on branch and descendants
- `downstack` (alias: `ds`) - Commands on branch and ancestors
- `log` (alias: `l`) - Commands to log stacks
- `repo` (alias: `r`) - Repository configuration
- `user` (alias: `u`) - User configuration settings
- `auth` - GitHub authentication
- `continue` (alias: `cont`) - Resume halted commands
- `feedback` - User feedback commands
- `dev` - Development/internal commands
- `demo` - Demo command
- `completion` - Shell completion generation
- `fish` - Fish shell configuration

### Global Options

All commands support the following global options:

- `--interactive/--no-interactive` - Prompt the user (default: enabled)
- `-q, --quiet` - Minimize output to the terminal
- `--verify/--no-verify` - Run git hooks (default: enabled)
- `--debug` - Display debug output

### Branch Commands

- `branch create [name]` (alias: `c`) - Create new branch stacked on current
- `branch checkout [branch]` (alias: `co`) - Switch to a branch
- `branch delete [name]` (alias: `dl`) - Delete a branch and metadata
- `branch rename` - Rename current branch
- `branch track [branch]` (alias: `tr`) - Start tracking branch with parent
- `branch untrack` - Stop tracking current branch
- `branch fold` (alias: `f`) - Fold branch changes into parent
- `branch split` - Split current branch commits
- `branch squash` - Squash all commits in branch
- `branch edit` - Edit downstack branches
- `branch restack` (alias: `r`) - Ensure branch based on parent
- `branch submit` (alias: `s`) - Force push and create/update PR
- `branch up [steps]` (alias: `u`) - Switch to child branch
- `branch down [steps]` (alias: `d`) - Switch to parent branch
- `branch bottom` - Switch to bottom branch
- `branch top` - Switch to top branch
- `branch info` (alias: `i`) - Display branch information
- `branch unbranch` - Convert branch to regular git branch

### Commit Commands

- `commit create [message]` (alias: `c`) - Create commit and restack upstack branches
- `commit amend` (alias: `a`) - Amend most recent commit and restack

### Stack Commands

- `stack submit` (alias: `s`) - Force push all branches in stack, create/update PRs
- `stack restack` (alias: `r`) - Restack entire current stack
- `stack test` (alias: `t`) - Test entire stack

### Upstack Commands

- `upstack submit` (alias: `s`) - Submit all upstack branches as PRs
- `upstack restack` (alias: `r`) - Restack all upstack branches
- `upstack test` (alias: `t`) - Test all upstack branches
- `upstack onto <base>` - Rebase upstack branches onto base

### Downstack Commands

- `downstack submit` (alias: `s`) - Submit all downstack branches as PRs
- `downstack restack` (alias: `r`) - Restack all downstack branches
- `downstack test` (alias: `t`) - Test all downstack branches
- `downstack edit` (alias: `e`) - Edit downstack branches
- `downstack get` (alias: `g`) - Get downstack information
- `downstack track` (alias: `tr`) - Track downstack branches

### Log Commands

- `log default` - Default log format
- `log long` - Long format log
- `log short` - Short format log

### Repo Commands

- `repo init` (alias: `i`) - Create/regenerate .graphite_repo_config file
- `repo name` - Get/set repository name
- `repo owner` - Get/set repository owner
- `repo remote` - Get/set repository remote URL
- `repo sync` - Sync repo configuration
- `repo pr-templates` - Get/set PR templates
- `repo disable-github` - Disable GitHub integration

### User Commands

- `user editor` - Get/set default editor
- `user pager` - Get/set default pager
- `user branch-prefix` - Get/set branch prefix
- `user branch-date` - Get/set branch date format
- `user restack-date` - Get/set restack date format
- `user branch-replacement` - Get/set branch name replacement rules
- `user submit-body` - Get/set PR body template
- `user tips` - Enable/disable CLI tips

## Examples

```bash
# Create a new branch
python3 /workspace/dst/__main__.py branch create my-feature

# Create a branch with a commit
python3 /workspace/dst/__main__.py branch create my-feature -m "Add new feature"

# Switch to a branch
python3 /workspace/dst/__main__.py branch checkout my-branch

# Submit a PR
python3 /workspace/dst/__main__.py branch submit --draft

# Submit stack with reviewers
python3 /workspace/dst/__main__.py stack submit --reviewers "user1,user2"

# Use aliases
python3 /workspace/dst/__main__.py b c  # branch create
python3 /workspace/dst/__main__.py c a  # commit amend
python3 /workspace/dst/__main__.py s s  # stack submit

# Use global flags
python3 /workspace/dst/__main__.py --quiet --no-interactive branch create
python3 /workspace/dst/__main__.py --debug branch info
```

## Implementation Notes

- Built with Click framework for Python
- Implements identical CLI structure to TypeScript version
- All commands, subcommands, aliases, and flags match the original
- Global options work across all commands
- Version: 0.2.4

## Testing

The implementation has been tested to ensure:

1. Dependencies install without errors
2. All commands and subcommands are accessible
3. All flags and options work correctly
4. Aliases function properly
5. Global options are available on all commands
6. Help text is informative and matches expected format
