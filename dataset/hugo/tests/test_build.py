#!/usr/bin/env python3
"""
Auto-generated pytest tests for Hugo build commands.
Generated from testscripts/commands/*.txt files.

These tests verify Hugo CLI behavior through the standardized interface.
"""

import subprocess
import json
import os
from pathlib import Path


def test_hugo(hugo_site):
    """Test the hugo command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home|IsServer: {{ hugo.IsServer }};IsProduction: {{ hugo.IsProduction }}|')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Title: {{ .Title }}')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('---\ntitle: "P1"\n---\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search('Pages.*|1', result_0.stdout), "stdout should match expected pattern"
    assert re.search('Total in', result_0.stdout), "stdout should match expected pattern"
    assert (site_dir / "public/index.html").exists(), f"File should exist: public/index.html"
    assert (site_dir / "public/p1/index.html").exists(), f"File should exist: public/p1/index.html"
    assert re.search('IsServer: false;IsProduction: true', (site_dir / "public/index.html").read_text()), "File public/index.html should contain expected pattern"

def test_hugo_build(hugo_site):
    """Test the hugo build command (alias for hugo)"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home|IsServer: {{ hugo.IsServer }};IsProduction: {{ hugo.IsProduction }}|')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Title: {{ .Title }}')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('---\ntitle: "P1"\n---\n')

    # Test commands
    result_0 = hugo_site.run("build")
    assert re.search('Pages.*|1', result_0.stdout), "stdout should match expected pattern"
    assert re.search('Total in', result_0.stdout), "stdout should match expected pattern"
    assert (site_dir / "public/index.html").exists(), f"File should exist: public/index.html"
    assert (site_dir / "public/p1/index.html").exists(), f"File should exist: public/p1/index.html"
    assert re.search('IsServer: false;IsProduction: true', (site_dir / "public/index.html").read_text()), "File public/index.html should contain expected pattern"
