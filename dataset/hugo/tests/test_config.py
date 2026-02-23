#!/usr/bin/env python3
"""
Auto-generated pytest tests for Hugo config commands.
Generated from testscripts/commands/*.txt files.

These tests verify Hugo CLI behavior through the standardized interface.
"""

import subprocess
import json
import os
from pathlib import Path


def test_hugo_configprod(hugo_site):
    """Test the hugo command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('myparam: {{ site.Params.myparam }}§')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Title: {{ .Title }}')
    (site_dir / "config/development/params.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "config/development/params.toml").write_text('myparam = "dev"')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('---\ntitle: "P1"\n---\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search('myparam: §', (site_dir / "public/index.html").read_text()), "File public/index.html should contain expected pattern"

def test_config_cachedir(hugo_site):
    """Test from config__cachedir.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL="https://example.com/"\ntitle="My New Hugo Site"\n')

    # Test commands
    result_0 = hugo_site.run("config")
    result_1 = hugo_site.run("config")

def test_hugo_configdir(hugo_site):
    """Test from hugo__configdir.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "config/_default/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "config/_default/hugo.toml").write_text('baseURL = "https://example.com/"\ndisableKinds = ["RSS", "page", "sitemap", "robotsTXT", "404", "taxonomy", "term", "home"]')

    # Test commands
    result_0 = hugo_site.run("")
    assert not result_0.stderr.strip(), "stderr should be empty"

def test_hugo_publishdir_in_config(hugo_site):
    """Test the hugo command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]\npublishDir = "newpublic"')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search('Home', (site_dir / "newpublic/index.html").read_text()), "File newpublic/index.html should contain expected pattern"

def test_server_error_recovery_edit_config(hugo_site):
    """Test the hugo server command when adding an error to a config file and then fixing it."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Server Test"\nbaseURL = "https://example.org/"\ndisableKinds = ["taxonomy", "term", "sitemap"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Title: {{ .Title }}|BaseURL: {{ site.BaseURL }}|')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Title: {{ .Title }}|BaseURL: {{ site.BaseURL }}|')
    (site_dir / "content/_index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/_index.md").write_text('---\ntitle: Hugo Home\n---')
    (site_dir / "content/p1/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1/index.md").write_text('---\ntitle: P1\n---')
    (site_dir / "content/p2/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p2/index.md").write_text('---\ntitle: P2\n---')
    (site_dir / "static/staticfiles/static.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/staticfiles/static.txt").write_text('static\n\n\n\n')

    # Test commands
    # Build and verify

def test_config(hugo_site):
    """Test the config command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL="https://example.com/"\ntitle="My New Hugo Site"\n')

    # Test commands
    result_0 = hugo_site.run("config -h")
    assert re.search('Display site configuration', result_0.stdout), "stdout should match expected pattern"
    result_2 = hugo_site.run("config")
    assert re.search('baseurl = .https://example.com/', result_2.stdout), "stdout should match expected pattern"
    result_4 = hugo_site.run("config --format json")
    assert re.search('\\"baseurl\\": \\"https://example.com/\\",', result_4.stdout), "stdout should match expected pattern"
    result_6 = hugo_site.run("config mounts -h")
    assert re.search('Print the configured file mounts', result_6.stdout), "stdout should match expected pattern"
    result_8 = hugo_site.run("config mounts")
    assert re.search('\\"source\\": \\"content\\",', result_8.stdout), "stdout should match expected pattern"
