#!/usr/bin/env python3
"""
Auto-generated pytest tests for Hugo new commands.
Generated from testscripts/commands/*.txt files.

These tests verify Hugo CLI behavior through the standardized interface.
"""

import subprocess
import json
import os
from pathlib import Path


def test_new_content_archetypedir(hugo_site):
    """Test from new_content_archetypedir.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\n[languages]\n[languages.en]\nlanguageName = "English"\nweight = 1\n[languages.no]\nlanguageName = "Norsk"\nweight = 2\n')
    (site_dir / "archetypes/mybundle/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "archetypes/mybundle/index.md").write_text('---\ntitle: "{{ replace .Name "-" " " | title }}"\ndate: {{ .Date }}\ndraft: true\n---\n\nSite Lang: {{ site.Language.Lang  }}.\t')
    (site_dir / "archetypes/mybundle/index.no.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "archetypes/mybundle/index.no.md").write_text('---\ntitle: "{{ replace .Name "-" " " | title }}"\ndate: {{ .Date }}\ndraft: true\n---\n\nSite Lang: {{ site.Language.Lang  }}.\t\n')
    (site_dir / "archetypes/mybundle/file.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "archetypes/mybundle/file.txt").write_text('A text file.\n\n\n\n\n')

    # Test commands
    result_0 = hugo_site.run("new content --kind mybundle post/first-post")
    assert re.search('First Post', (site_dir / "content/post/first-post/index.md").read_text()), "File content/post/first-post/index.md should contain expected pattern"
    assert re.search('Site Lang: en', (site_dir / "content/post/first-post/index.md").read_text()), "File content/post/first-post/index.md should contain expected pattern"
    assert re.search('Site Lang: no', (site_dir / "content/post/first-post/index.no.md").read_text()), "File content/post/first-post/index.no.md should contain expected pattern"
    assert re.search('A text file.', (site_dir / "content/post/first-post/file.txt").read_text()), "File content/post/first-post/file.txt should contain expected pattern"
