#!/usr/bin/env python3
"""
Auto-generated pytest tests for Hugo flags commands.
Generated from testscripts/commands/*.txt files.

These tests verify Hugo CLI behavior through the standardized interface.
"""

import subprocess
import json
import os
from pathlib import Path


def test_hugo_flags(hugo_site):
    """Test the hugo command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Test"')
    (site_dir / "myconfig.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myconfig.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]\n[params]\nfoo = "bar"')
    (site_dir / "myconfigdir/_default/params.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myconfigdir/_default/params.toml").write_text('bar = "baz"')
    (site_dir / "mysource/layouts/index.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "mysource/layouts/index.html").write_text('<body>\nHome: {{ .Permalink }}, Time: {{ now }}\n</body>\nEnvironment: {{ hugo.Environment }}, foo: {{ .Site.Params.foo }}, bar: {{ .Site.Params.bar }}')
    (site_dir / "mysource/layouts/_default/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "mysource/layouts/_default/single.html").write_text('Title: {{ .Title }}')
    (site_dir / "mysource/content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "mysource/content/p1.md").write_text('---\ntitle: "P1"\n---\n')

    # Test commands
    result_0 = hugo_site.run("--baseURL http://example.com/ --minify --destination ${WORK}/newpublic --clock 2021-11-06T22:30:00.00+09:00 -e staging --config ${WORK}/myconfig --configDir ${WORK}/myconfigdir -s mysource")
    assert re.search('Pages.*|1', result_0.stdout), "stdout should match expected pattern"
    assert re.search('Total in', result_0.stdout), "stdout should match expected pattern"
    assert re.search('Home: http://example.com/, Time: 2021-11-06', (site_dir / "newpublic/index.html").read_text()), "File newpublic/index.html should contain expected pattern"
    assert re.search('Environment: staging, foo: bar, bar: baz', (site_dir / "newpublic/index.html").read_text()), "File newpublic/index.html should contain expected pattern"
    assert re.search('<body>Home', (site_dir / "newpublic/index.html").read_text()), "File newpublic/index.html should contain expected pattern"
    result_6 = hugo_site.run("--quiet")
    assert re.search('.', result_6.stdout), "stdout should match expected pattern"
