#!/usr/bin/env python3
"""
Auto-generated pytest tests for Hugo errors commands.
Generated from testscripts/commands/*.txt files.

These tests verify Hugo CLI behavior through the standardized interface.
"""

import subprocess
import json
import os
from pathlib import Path


def test_hugo_errors(hugo_site):
    """Testing error output. The hugo mod get command handles flags a little special, but the -h flag should print the help."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('invalid: toml\n')

    # Test commands
    result_0 = hugo_site.run("mod get -h")
    assert re.search('Resolves dependencies in your current Hugo project', result_0.stdout), "stdout should match expected pattern"
    result_2 = hugo_site.run("--asdf")
    assert result_2.returncode != 0, "Expected command to fail"
    assert re.search('unknown flag: --asdf', result_2.stderr), "stderr should match expected pattern"
    assert re.search('hugo is the main command', result_2.stdout), "stdout should match expected pattern"
    result_6 = hugo_site.run("")
    assert result_6.returncode != 0, "Expected command to fail"
    assert not re.search('hugo is the main command', result_6.stdout), "stdout should NOT match pattern"
    assert re.search('failed to load config', result_6.stderr), "stderr should match expected pattern"

def test_commands_errors(hugo_site):
    """Testing various error situations."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("mods")
    assert result_0.returncode != 0, "Expected command to fail"
    assert re.search('unknown command "mods" for "hugo', result_0.stderr), "stderr should match expected pattern"
    assert re.search('Did you mean this\\?', result_0.stderr), "stderr should match expected pattern"
    result_4 = hugo_site.run("mod clea")
    assert result_4.returncode != 0, "Expected command to fail"
    assert re.search('Did you mean this\\?', result_4.stderr), "stderr should match expected pattern"
    assert re.search('clean', result_4.stderr), "stderr should match expected pattern"
    result_8 = hugo_site.run("mod foo")
    assert result_8.returncode != 0, "Expected command to fail"
    assert re.search('unknown command "foo" for "hugo mod', result_8.stderr), "stderr should match expected pattern"
