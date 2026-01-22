#!/usr/bin/env python3
"""
Auto-generated pytest tests for Hugo all commands commands.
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
    assert re.search(r'myparam: §', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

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
    assert re.search(r'Pages.*|1', result_0.stdout), f"stdout should match 'Pages.*|1'"
    assert re.search(r'Total in', result_0.stdout), f"stdout should match 'Total in'"
    assert (site_dir / "public/index.html").exists(), f"File should exist: public/index.html"
    assert (site_dir / "public/p1/index.html").exists(), f"File should exist: public/p1/index.html"
    assert re.search(r'IsServer: false;IsProduction: true', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_deprecate(hugo_site):
    """Test deprecation logging."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.com/"\ndisableKinds = ["taxonomy", "term"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Deprecate:\n{{ if eq hugo.Environment "info" }}\n    {{ debug.TestDeprecationInfo "item" "alternative" }}\n{{ end }}\n{{ if eq hugo.Environment "warn" }}\n    {{ debug.TestDeprecationWarn "item" "alternative" }}\n{{ end }}\n{{ if eq hugo.Environment "error" }}\n    {{ debug.TestDeprecationErr "item" "alternative" }}\n{{ end }}')

    # Test commands
    result_0 = hugo_site.run("-e info --logLevel info")
    assert re.search(r'INFO deprecated: item was deprecated in Hugo', result_0.stderr), f"stderr should match 'INFO deprecated: item was deprecated in Hugo'"
    result_2 = hugo_site.run("-e warn --logLevel warn")
    assert re.search(r'WARN deprecated: item was deprecated in Hugo', result_2.stderr), f"stderr should match 'WARN deprecated: item was deprecated in Hugo'"
    result_4 = hugo_site.run("-e error --logLevel warn")
    assert result_4.returncode != 0, "Expected command to fail"
    assert re.search(r'ERROR deprecated: item was deprecated in Hugo', result_4.stderr), f"stderr should match 'ERROR deprecated: item was deprecated in Hugo'"

def test_new(hugo_site):
    """Test the new command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "myexistingsite/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myexistingsite/hugo.toml").write_text('theme = "mytheme"')
    (site_dir / "myexistingsite/content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myexistingsite/content/p1.md").write_text('---\ntitle: "P1"\n---')
    (site_dir / "myexistingsite/themes/mytheme/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myexistingsite/themes/mytheme/hugo.toml").write_text('')
    (site_dir / "myexistingsite/themes/mytheme/archetypes/post.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myexistingsite/themes/mytheme/archetypes/post.md").write_text('---\ntitle: "{{ replace .Name "-" " " | title }}"\ndate: {{ .Date }}\ndraft: true\n---\n\nDummy content.\n')
    (site_dir / "archetype-golden-json.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "archetype-golden-json.md").write_text('{\n   "date": "{{ .Date }}",\n   "draft": true,\n   "title": "{{ replace .File.ContentBaseName \\"-\\" \\" \\" | title }}"\n}')
    (site_dir / "archetype-golden-toml.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "archetype-golden-toml.md").write_text('+++\ndate = \'{{ .Date }}\'\ndraft = true\ntitle = \'{{ replace .File.ContentBaseName "-" " " | title }}\'\n+++')
    (site_dir / "archetype-golden-yaml.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "archetype-golden-yaml.md").write_text('---\ndate: \'{{ .Date }}\'\ndraft: true\ntitle: \'{{ replace .File.ContentBaseName "-" " " | title }}\'\n---\n')

    # Test commands
    result_0 = hugo_site.run("new site -h")
    assert re.search(r'Create a new site at the specified path.', result_0.stdout), f"stdout should match 'Create a new site at the specified path.'"
    result_2 = hugo_site.run("new site my-yaml-site --format yml")
    assert (site_dir / "my-yaml-site/hugo.yml").exists(), f"File should exist: my-yaml-site/hugo.yml"
    result_4 = hugo_site.run("new site mysite -f")
    assert re.search(r'Congratulations! Your new Hugo site was created in', result_4.stdout), f"stdout should match 'Congratulations! Your new Hugo site was created in'"
    assert (site_dir / "archetypes/default.md").exists(), f"File should exist: archetypes/default.md"
    assert (site_dir / "hugo.toml").exists(), f"File should exist: hugo.toml"
    assert (site_dir / "assets").exists(), f"Path should exist: assets"
    assert (site_dir / "content").exists(), f"Path should exist: content"
    assert (site_dir / "data").exists(), f"Path should exist: data"
    assert (site_dir / "i18n").exists(), f"Path should exist: i18n"
    assert (site_dir / "layouts").exists(), f"Path should exist: layouts"
    assert (site_dir / "static").exists(), f"Path should exist: static"
    assert (site_dir / "themes").exists(), f"Path should exist: themes"
    assert (site_dir / "resources").exists(), f"Path should exist: resources"
    result_16 = hugo_site.run("new theme -h")
    assert re.search(r'Create a new theme with the specified name in the ./themes directory.', result_16.stdout), f"stdout should match 'Create a new theme with the specified name in the ./themes directory.'"
    result_18 = hugo_site.run("new theme mytheme --format yml")
    assert re.search(r'Creating new theme', result_18.stdout), f"stdout should match 'Creating new theme'"
    assert (site_dir / "resources").exists(), f"Path should exist: resources"
    assert (site_dir / "archetypes/default.md").exists(), f"File should exist: archetypes/default.md"
    assert (site_dir / "assets/css/main.css").exists(), f"File should exist: assets/css/main.css"
    assert (site_dir / "assets/js/main.js").exists(), f"File should exist: assets/js/main.js"
    assert (site_dir / "content/_index.md").exists(), f"File should exist: content/_index.md"
    assert (site_dir / "content/posts/_index.md").exists(), f"File should exist: content/posts/_index.md"
    assert (site_dir / "content/posts/post-1.md").exists(), f"File should exist: content/posts/post-1.md"
    assert (site_dir / "content/posts/post-2.md").exists(), f"File should exist: content/posts/post-2.md"
    assert (site_dir / "content/posts/post-3/bryce-canyon.jpg").exists(), f"File should exist: content/posts/post-3/bryce-canyon.jpg"
    assert (site_dir / "content/posts/post-3/index.md").exists(), f"File should exist: content/posts/post-3/index.md"
    assert (site_dir / "layouts/baseof.html").exists(), f"File should exist: layouts/baseof.html"
    assert (site_dir / "layouts/home.html").exists(), f"File should exist: layouts/home.html"
    assert (site_dir / "layouts/section.html").exists(), f"File should exist: layouts/section.html"
    assert (site_dir / "layouts/page.html").exists(), f"File should exist: layouts/page.html"
    assert (site_dir / "layouts/taxonomy.html").exists(), f"File should exist: layouts/taxonomy.html"
    assert (site_dir / "layouts/term.html").exists(), f"File should exist: layouts/term.html"
    assert (site_dir / "layouts/_partials/footer.html").exists(), f"File should exist: layouts/_partials/footer.html"
    assert (site_dir / "layouts/_partials/head.html").exists(), f"File should exist: layouts/_partials/head.html"
    assert (site_dir / "layouts/_partials/head/css.html").exists(), f"File should exist: layouts/_partials/head/css.html"
    assert (site_dir / "layouts/_partials/head/js.html").exists(), f"File should exist: layouts/_partials/head/js.html"
    assert (site_dir / "layouts/_partials/header.html").exists(), f"File should exist: layouts/_partials/header.html"
    assert (site_dir / "layouts/_partials/menu.html").exists(), f"File should exist: layouts/_partials/menu.html"
    assert (site_dir / "layouts/_partials/terms.html").exists(), f"File should exist: layouts/_partials/terms.html"
    assert (site_dir / "static/favicon.ico").exists(), f"File should exist: static/favicon.ico"
    assert (site_dir / "hugo.yml").exists(), f"File should exist: hugo.yml"
    assert (site_dir / "data").exists(), f"Path should exist: data"
    assert (site_dir / "i18n").exists(), f"Path should exist: i18n"
    result_47 = hugo_site.run("new -h")
    assert re.search(r'Create a new content file.', result_47.stdout), f"stdout should match 'Create a new content file.'"
    result_49 = hugo_site.run("new posts/my-first-post.md")
    assert (site_dir / "content/posts/my-first-post.md").exists(), f"File should exist: content/posts/my-first-post.md"
    result_51 = hugo_site.run("new post/foo.md -t mytheme")
    assert re.search(r'Dummy content', (site_dir / "content/post/foo.md").read_text()), f"File content/post/foo.md should contain pattern"
    result_53 = hugo_site.run("new site json-site --format json")
    result_54 = hugo_site.run("new site toml-site --format toml")
    result_55 = hugo_site.run("new site yaml-site --format yaml")

def test_hugo_processingstats(hugo_site):
    """Test from hugo__processingstats.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "content/en/bundle1/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/en/bundle1/index.md").write_text('')
    (site_dir / "content/en/bundle2/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/en/bundle2/index.md").write_text('')
    (site_dir / "content/fr/bundle1/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/fr/bundle1/index.md").write_text('')
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('disableKinds = ["taxonomy", "term", "RSS", "sitemap", "robotsTXT", "404"]\ndefaultLanguage = "en"\ndefaultLanguageInSubdir = true\nbaseURL = "https://example.com/"\n[languages]\n    [languages.en]\n        languageName = "English"\n        weight = 1\n        title = "English Title"\n        contentDir = "content/en"\n    [languages.fr]\n        languageName = "French"\n        weight = 2\n        title = "French Title"\n        contentDir = "content/fr"')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Single.\n{{ range .Resources }}\n{{ $img := .Resize "3x" }}\nResized: {{ $img.RelPermalink }}\n{{ end }}\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search(r'Pages.*3.*2', result_0.stdout), f"stdout should match 'Pages.*3.*2'"
    assert re.search(r'Processed images.*2.*1', result_0.stdout), f"stdout should match 'Processed images.*2.*1'"
    assert re.search(r'Static files.*4 |', result_0.stdout), f"stdout should match 'Static files.*4 |'"
    assert re.search(r'p1.gif', result_0.stdout), f"stdout should match 'p1.gif'"
    assert re.search(r'p2.gif', result_0.stdout), f"stdout should match 'p2.gif'"
    assert re.search(r'p3.gif', result_0.stdout), f"stdout should match 'p3.gif'"
    assert re.search(r'p4.gif', result_0.stdout), f"stdout should match 'p4.gif'"

def test_mod_hugodirectsum(hugo_site):
    """Test from mod__hugodirectsum.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org"\n[[module.imports]]\npath    = "github.com/bep/hugo-mod-nop"\nversion = "v1.0.0"')
    (site_dir / "layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/all.html").write_text('All.')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module foo\n\ngo 1.24.0')

    # Test commands
    result_0 = hugo_site.run("mod graph")
    assert re.search(r'foo', result_0.stdout), f"stdout should match 'foo'"
    assert re.search(r'github.com/bep/hugo-mod-nop v1.0.0 h1:NRDMRPCD\\+4dw5K8XvaZURvZJCfBMCifkRe6C6x6W4II=', (site_dir / "hugo.direct.sum").read_text()), f"File hugo.direct.sum should contain pattern"

def test_server_disablelivereload_config(hugo_site):
    """Test from server_disablelivereload__config.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]\ndisableLiveReload = true')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('<html>\n<head>\n</head>\n<body>\nHome.\n</body>\n</html>')

    # Test commands
    assert re.search(r'livereload', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_server_watch_moduleconfig(hugo_site):
    """Test from server__watch_moduleconfig.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Server Test"\nbaseURL = "https://example.org/"\ndisableKinds = ["section", "page", "taxonomy", "term", "RSS", "sitemap", "robotsTXT", "404"]\ntheme = "mytheme"')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('foo: {{ .Site.Params.foo }}')
    (site_dir / "themes/mytheme/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "themes/mytheme/hugo.toml").write_text('[params]\n    foo = "bar"\n')

    # Test commands
    # Build and verify

def test_list(hugo_site):
    """Test the hugo list commands."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org/"\ndisableKinds = ["taxonomy", "term"]')
    (site_dir / "content/draft.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/draft.md").write_text('---\ntitle: "The Draft"\nslug: "draft"\ndraft: true\ndate: 2019-01-01\nexpiryDate: 2032-01-01\npublishDate: 2018-01-01\n---')
    (site_dir / "content/expired.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/expired.md").write_text('---\ndate: 2018-01-01\nexpiryDate: 2019-01-01\n---')
    (site_dir / "content/future.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/future.md").write_text('---\ndate: 2030-01-01\n---')
    (site_dir / "content/draftfuture.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/draftfuture.md").write_text('---\ndate: 2030-01-01\ndraft: true\n---')
    (site_dir / "content/draftexpired.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/draftexpired.md").write_text('---\ndate: 2018-01-01\nexpiryDate: 2019-01-01\ndraft: true\n---')

    # Test commands
    result_0 = hugo_site.run("list drafts")
    assert re.search(r'.', result_0.stderr), f"stderr should match '.'"
    assert re.search(r'path,slug,title,date,expiryDate,publishDate,draft,permalink', result_0.stdout), f"stdout should match 'path,slug,title,date,expiryDate,publishDate,draft,permalink'"
    assert re.search(r'content/draft.md,draft,The Draft,2019-01-01T00:00:00Z,2032-01-01T00:00:00Z,2018-01-01T00:00:00Z,true,https://example.org/draft/', result_0.stdout), f"stdout should match 'content/draft.md,draft,The Draft,2019-01-01T00:00:00Z,2032-01-01T00:00:00Z,2018-01-01T00:00:00Z,true,https://example.org/draft/'"
    assert re.search(r'draftexpired.md', result_0.stdout), f"stdout should match 'draftexpired.md'"
    assert re.search(r'draftfuture.md', result_0.stdout), f"stdout should match 'draftfuture.md'"
    assert re.search(r'/expired.md', result_0.stdout), f"stdout should match '/expired.md'"
    result_7 = hugo_site.run("list future")
    assert re.search(r'path,slug,title,date,expiryDate,publishDate,draft,permalink', result_7.stdout), f"stdout should match 'path,slug,title,date,expiryDate,publishDate,draft,permalink'"
    assert re.search(r'future.md', result_7.stdout), f"stdout should match 'future.md'"
    assert re.search(r'draftfuture.md', result_7.stdout), f"stdout should match 'draftfuture.md'"
    assert re.search(r'expired.md', result_7.stdout), f"stdout should match 'expired.md'"
    result_12 = hugo_site.run("list expired")
    assert re.search(r'path,slug,title,date,expiryDate,publishDate,draft,permalink', result_12.stdout), f"stdout should match 'path,slug,title,date,expiryDate,publishDate,draft,permalink'"
    assert re.search(r'expired.md', result_12.stdout), f"stdout should match 'expired.md'"
    assert re.search(r'draftexpired.md', result_12.stdout), f"stdout should match 'draftexpired.md'"
    assert re.search(r'future.md', result_12.stdout), f"stdout should match 'future.md'"
    result_17 = hugo_site.run("list all")
    assert re.search(r'path,slug,title,date,expiryDate,publishDate,draft,permalink', result_17.stdout), f"stdout should match 'path,slug,title,date,expiryDate,publishDate,draft,permalink'"
    assert re.search(r'future.md', result_17.stdout), f"stdout should match 'future.md'"
    assert re.search(r'draft.md', result_17.stdout), f"stdout should match 'draft.md'"
    assert re.search(r'expired.md', result_17.stdout), f"stdout should match 'expired.md'"
    assert re.search(r'draftexpired.md', result_17.stdout), f"stdout should match 'draftexpired.md'"
    assert re.search(r'draftfuture.md', result_17.stdout), f"stdout should match 'draftfuture.md'"
    result_24 = hugo_site.run("list expired --clock 2000-01-01T00:00:00Z")
    assert re.search(r'expired.md', result_24.stdout), f"stdout should match 'expired.md'"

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

def test_warnf_stderr(hugo_site):
    """Issue #13074"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "page", "sitemap", "robotsTXT", "404", "taxonomy", "term"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home\n{{ warnf "This is a warning" }}\n\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search(r'warning', result_0.stderr), f"stderr should match 'warning'"
    assert re.search(r'warning', result_0.stdout), f"stdout should match 'warning'"

def test_server_disablelivereload(hugo_site):
    """Test from server_disablelivereload.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"\ndisableKinds = ["RSS", "sitemap", "robotsTXT", "404", "taxonomy", "term"]')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('<html>\n<head>\n</head>\n<body>\nHome.\n</body>\n</html>')

    # Test commands
    assert re.search(r'livereload', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_mod_vendor_versions(hugo_site):
    """Test from mod_vendor__versions.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org"\n[[module.imports]]\npath    = "github.com/bep/hugo-mod-misc/dummy-content"\nversion = "v0.2.0"\n[[module.imports]]\npath    = "github.com/bep/hugo-mod-misc/dummy-content"\nversion = "<=v0.1.0"\n[[module.imports.mounts]]\nsource = "content/blog/music/all-of-me"\ntarget = "content/all"')
    (site_dir / "layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/all.html").write_text('Title: {{ .Title }}|Summary: {{ .Summary }}|\nDeps: {{ range hugo.Deps}}{{ printf "%s@%s" .Path .Version }}|{{ end }}$\n\n')
    (site_dir / "golden/vendor.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/vendor.txt").write_text('# github.com/bep/hugo-mod-misc/dummy-content@v0.2.0 v0.2.0\n# github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0 v0.1.0')
    (site_dir / "golden/mounts.json").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/mounts.json").write_text('{\n   "path": "project",\n   "version": "",\n   "time": "0001-01-01T00:00:00Z",\n   "owner": "",\n   "dir": "$WORK",\n   "mounts": [\n      {\n         "source": "content",\n         "target": "content"\n      },\n      {\n         "source": "data",\n         "target": "data"\n      },\n      {\n         "source": "layouts",\n         "target": "layouts"\n      },\n      {\n         "source": "i18n",\n         "target": "i18n"\n      },\n      {\n         "source": "archetypes",\n         "target": "archetypes"\n      },\n      {\n         "source": "assets",\n         "target": "assets"\n      },\n      {\n         "source": "static",\n         "target": "static"\n      }\n   ]\n}\n{\n   "path": "github.com/bep/hugo-mod-misc/dummy-content",\n   "version": "v0.2.0",\n   "time": "0001-01-01T00:00:00Z",\n   "owner": "project",\n   "dir": "$WORK/_vendor/github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/",\n   "mounts": [\n      {\n         "source": "content",\n         "target": "content"\n      }\n   ]\n}\n{\n   "path": "github.com/bep/hugo-mod-misc/dummy-content",\n   "version": "v0.1.0",\n   "time": "0001-01-01T00:00:00Z",\n   "owner": "project",\n   "dir": "$WORK/_vendor/github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/",\n   "mounts": [\n      {\n         "source": "content/blog/music/all-of-me",\n         "target": "content/all"\n      }\n   ]\n}\n')

    # Test commands
    result_0 = hugo_site.run("mod vendor")
    assert re.search(r'github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/config.toml', result_0.stdout), f"stdout should match 'github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/config.toml'"
    assert re.search(r'github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/config.toml', result_0.stdout), f"stdout should match 'github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/config.toml'"
    assert re.search(r'github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/content/blog/music/all-of-me/index.md', result_0.stdout), f"stdout should match 'github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/content/blog/music/all-of-me/index.md'"
    assert re.search(r'github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/content/blog/music/blue-bossa/index.md', result_0.stdout), f"stdout should match 'github.com/bep/hugo-mod-misc/dummy-content@v0.2.0/content/blog/music/blue-bossa/index.md'"
    assert re.search(r'github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/content/blog/music/all-of-me/index.md', result_0.stdout), f"stdout should match 'github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/content/blog/music/all-of-me/index.md'"
    assert re.search(r"github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/content/blog/music/blue-bossa/index.md' # not mounted", result_0.stdout), f"stdout should match "github.com/bep/hugo-mod-misc/dummy-content@%3C%3Dv0.1.0/content/blog/music/blue-bossa/index.md' # not mounted""
    result_7 = hugo_site.run("mod graph")
    assert re.search(r'project github.com/bep/hugo-mod-misc/dummy-content@v0.2.0', result_7.stdout), f"stdout should match 'project github.com/bep/hugo-mod-misc/dummy-content@v0.2.0'"
    assert re.search(r'project github.com/bep/hugo-mod-misc/dummy-content@v0.1.0', result_7.stdout), f"stdout should match 'project github.com/bep/hugo-mod-misc/dummy-content@v0.1.0'"
    result_10 = hugo_site.run("config mounts")

def test_version(hugo_site):
    """Test the hugo version command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("-h")
    assert re.search(r'hugo is the main command, used to build your Hugo site', result_0.stdout), f"stdout should match 'hugo is the main command, used to build your Hugo site'"
    result_2 = hugo_site.run("version")
    assert re.search(r'hugo v.* BuildDate=unknown', result_2.stdout), f"stdout should match 'hugo v.* BuildDate=unknown'"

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
    assert re.search(r'Pages.*|1', result_0.stdout), f"stdout should match 'Pages.*|1'"
    assert re.search(r'Total in', result_0.stdout), f"stdout should match 'Total in'"
    assert (site_dir / "public/index.html").exists(), f"File should exist: public/index.html"
    assert (site_dir / "public/p1/index.html").exists(), f"File should exist: public/p1/index.html"
    assert re.search(r'IsServer: false;IsProduction: true', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_hugo_path_warnings_postprocess(hugo_site):
    """Test from hugo__path-warnings-postprocess.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('')
    (site_dir / "assets/css/styles.css").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "assets/css/styles.css").write_text('body {\n  background-color: #000;\n}')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('')
    (site_dir / "content/p2.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p2.md").write_text('')
    (site_dir / "content/p3.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p3.md").write_text('')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('{{ $css := resources.Get "css/styles.css" }}\n{{ $css := $css | minify | fingerprint | resources.PostProcess  }}\nCSS: {{ $css.RelPermalink }}\n{{ .Title }}\n\n')

    # Test commands
    result_0 = hugo_site.run("--printPathWarnings")
    assert re.search(r'Duplicate', result_0.stdout), f"stdout should match 'Duplicate'"

def test_mod_disable(hugo_site):
    """Test from mod__disable.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Test"\n[module]\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withconfigtoml"\ndisable = true\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withhugotoml"')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module foo\ngo 1.19\n\n')

    # Test commands
    result_0 = hugo_site.run("mod graph")
    assert re.search(r'withhugotoml.*commonmod', result_0.stdout), f"stdout should match 'withhugotoml.*commonmod'"

def test_hugo_errors(hugo_site):
    """Testing error output. The hugo mod get command handles flags a little special, but the -h flag should print the help."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('invalid: toml\n')

    # Test commands
    result_0 = hugo_site.run("mod get -h")
    assert re.search(r'Resolves dependencies in your current Hugo project', result_0.stdout), f"stdout should match 'Resolves dependencies in your current Hugo project'"
    result_2 = hugo_site.run("--asdf")
    assert result_2.returncode != 0, "Expected command to fail"
    assert re.search(r'unknown flag: --asdf', result_2.stderr), f"stderr should match 'unknown flag: --asdf'"
    assert re.search(r'hugo is the main command', result_2.stdout), f"stdout should match 'hugo is the main command'"
    result_6 = hugo_site.run("")
    assert result_6.returncode != 0, "Expected command to fail"
    assert re.search(r'hugo is the main command', result_6.stdout), f"stdout should match 'hugo is the main command'"
    assert re.search(r'failed to load config', result_6.stderr), f"stderr should match 'failed to load config'"

def test_hugo_configdev_environment(hugo_site):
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
    assert re.search(r'myparam: dev§', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"
    result_2 = hugo_site.run("-e production")
    assert re.search(r'myparam: §', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_mod_tidy(hugo_site):
    """Test hugo mod tidy."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Test"')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('go 1.19\n\nrequire github.com/bep/empty-hugo-module v1.0.0\n\nmodule github.com/gohugoio/testmod')
    (site_dir / "golden/go.mod.cleaned").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/go.mod.cleaned").write_text('go 1.19\n\n\nmodule github.com/gohugoio/testmod\n')

    # Test commands
    result_0 = hugo_site.run("mod tidy")

def test_hugo_minify_issue13988(hugo_site):
    """Test from hugo__minify_issue13988.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text("disableKinds = ['page','rss','section','sitemap','taxonomy','term']")
    (site_dir / "content/_index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/_index.md").write_text('one\n\ntwo')
    (site_dir / "layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/all.html").write_text('{{ .Content }}\n')

    # Test commands
    result_0 = hugo_site.run("--minify --logLevel=info")
    assert re.search(r'deprecated', result_0.stderr), f"stderr should match 'deprecated'"
    assert re.search(r'<p>one</p><p>two</p>', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_mod_npm(hugo_site):
    """Test mod npm."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org/"\n[module]\n[[module.imports]]\npath="github.com/gohugoio/hugoTestModule2"\n\n')
    (site_dir / "golden/package.json").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/package.json").write_text('{\n  "comments": {\n    "dependencies": {\n      "react-dom": "github.com/gohugoio/hugoTestModule2"\n    },\n    "devDependencies": {\n      "@babel/cli": "github.com/gohugoio/hugoTestModule2",\n      "@babel/core": "github.com/gohugoio/hugoTestModule2",\n      "@babel/preset-env": "github.com/gohugoio/hugoTestModule2",\n      "postcss-cli": "github.com/gohugoio/hugoTestModule2",\n      "tailwindcss": "github.com/gohugoio/hugoTestModule2"\n    }\n  },\n  "dependencies": {\n    "react-dom": "^16.13.1"\n  },\n  "devDependencies": {\n    "@babel/cli": "7.8.4",\n    "@babel/core": "7.9.0",\n    "@babel/preset-env": "7.9.5",\n    "postcss-cli": "7.1.0",\n    "tailwindcss": "1.2.0"\n  },\n  "name": "script-mod_npm",\n  "version": "0.1.0"\n}')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module github.com/gohugoio/hugoTestModule\ngo 1.20\n')

    # Test commands
    result_0 = hugo_site.run("mod npm pack")

def test_hugo_path_warnings(hugo_site):
    """Test from hugo__path-warnings.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('')
    (site_dir / "assets/css/styles.css").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "assets/css/styles.css").write_text('body {\n  background-color: #000;\n}')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('---\nurl: /p1/\n---')
    (site_dir / "content/p2.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p2.md").write_text('---\nurl: /p1/\n---')
    (site_dir / "content/p3.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p3.md").write_text('---\nurl: /p1/\n---')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Single.\n\n')

    # Test commands
    result_0 = hugo_site.run("--printPathWarnings")
    assert re.search(r'Duplicate', result_0.stderr), f"stderr should match 'Duplicate'"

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
    assert re.search(r'Pages.*|1', result_0.stdout), f"stdout should match 'Pages.*|1'"
    assert re.search(r'Total in', result_0.stdout), f"stdout should match 'Total in'"
    assert re.search(r'Home: http://example.com/, Time: 2021-11-06', (site_dir / "newpublic/index.html").read_text()), f"File newpublic/index.html should contain pattern"
    assert re.search(r'Environment: staging, foo: bar, bar: baz', (site_dir / "newpublic/index.html").read_text()), f"File newpublic/index.html should contain pattern"
    assert re.search(r'<body>Home', (site_dir / "newpublic/index.html").read_text()), f"File newpublic/index.html should contain pattern"
    result_6 = hugo_site.run("--quiet")
    assert re.search(r'.', result_6.stdout), f"stdout should match '.'"

def test_mod_get_u(hugo_site):
    """Test from mod_get_u.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Update Test"\ntheme = ["my-theme"]\n[module]\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withconfigtoml"\ndisable = true\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withhugotoml"')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module foo\ngo 1.20\nrequire (\n  github.com/gohugoio/hugo-mod-integrationtests/withhugotoml v1.1.0 // indirect\n  github.com/gohugoio/hugo-mod-integrationtests/commonmod v0.0.0-20230823103305-919cefe8a425 // indirect\n)')
    (site_dir / "themes/my-theme/dummy.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "themes/my-theme/dummy.txt").write_text('MY THEME\n')

    # Test commands
    result_0 = hugo_site.run("mod get -u")
    result_1 = hugo_site.run("mod graph")
    assert re.search(r'commonmod@v1.0.1.*commonmod2@v1.0.2', result_1.stdout), f"stdout should match 'commonmod@v1.0.1.*commonmod2@v1.0.2'"

def test_hugo_configdir(hugo_site):
    """Test from hugo__configdir.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "config/_default/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "config/_default/hugo.toml").write_text('baseURL = "https://example.com/"\ndisableKinds = ["RSS", "page", "sitemap", "robotsTXT", "404", "taxonomy", "term", "home"]')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search(r'.', result_0.stderr), f"stderr should match '.'"

def test_server_render_static_to_disk(hugo_site):
    """Test the hugo server command. We run these tests in parallel so let Hugo decide which port to use."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Server Test"\nbaseURL = "https://example.org/"\ndisableKinds = ["taxonomy", "term", "sitemap"]\ndefaultContentLanguage = "en"\ndefaultContentLanguageInSubdir = true\n[[module.mounts]]\nsource = \'static/en\'\ntarget = \'static\'\nlang = \'en\'\n[[module.mounts]]\nsource = \'static/fr\'\ntarget = \'static\'\nlang = \'fr\'\n\n\n[languages]\n[languages.en]\nlanguageName = "English"\ntitle = "Hugo Server Test"\nweight = 1\n[languages.fr]\ntitle = "Hugo Serveur Test"\nlanguageName = "Français"\nweight = 2\n')
    (site_dir / "static/en/mystatic.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/en/mystatic.txt").write_text('This is a static file in English.')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Title: {{ .Title }}|BaseURL: {{ site.BaseURL }}|\n\n\n')

    # Test commands
    assert (site_dir / "public/index.html").exists(), f"Path should exist: public/index.html"
    assert (site_dir / "public/mystatic.txt").exists(), f"Path should exist: public/mystatic.txt"

def test_server_render_to_memory(hugo_site):
    """Test the hugo server command. We run these tests in parallel so let Hugo decide which port to use. Deliberately using the alias 'serve' here."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Server Test"\nbaseURL = "https://example.org/"\ndisableKinds = ["taxonomy", "term", "sitemap"]')
    (site_dir / "static/mystatic.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/mystatic.txt").write_text('This is a static file.')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Title: {{ .Title }}|BaseURL: {{ site.BaseURL }}|\n\n\n')

    # Test commands
    result_0 = hugo_site.run("serve --renderToMemory &")
    assert (site_dir / "public/index.html").exists(), f"Path should exist: public/index.html"
    assert (site_dir / "public/mystatic.txt").exists(), f"Path should exist: public/mystatic.txt"
    assert re.search(r'.', result_0.stderr), f"stderr should match '.'"

def test_mod_get(hugo_site):
    """Test from mod_get.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Test"\n[module]\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withconfigtoml"\ndisable = true\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withhugotoml"')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module foo\ngo 1.20\n\n')

    # Test commands
    result_0 = hugo_site.run("mod get")
    assert re.search(r'withhugotoml.*v1.1.0', result_0.stderr), f"stderr should match 'withhugotoml.*v1.1.0'"

def test_server_error_recovery_edit_content(hugo_site):
    """Test the hugo server command when adding a front matter error to a content file and then fixing it."""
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

def test_import_jekyll(hugo_site):
    """Test the import + import jekyll command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "myjekyllsite/_posts/2012-01-18-hello-world.markdown").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myjekyllsite/_posts/2012-01-18-hello-world.markdown").write_text('---\nlayout: post\ntitle: "Hello World"\n---\nHello world!\n')

    # Test commands
    result_0 = hugo_site.run("import -h")
    assert re.search(r'Import a site from another system', result_0.stdout), f"stdout should match 'Import a site from another system'"
    result_2 = hugo_site.run("import jekyll -h")
    assert re.search(r'hugo import from Jekyll\\.', result_2.stdout), f"stdout should match 'hugo import from Jekyll\\.'"
    result_4 = hugo_site.run("import jekyll myjekyllsite myhugosite")
    assert re.search(r'example\\.org', (site_dir / "myhugosite/hugo.yaml").read_text()), f"File myhugosite/hugo.yaml should contain pattern"

def test_env(hugo_site):
    """Test the hugo env command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("env")
    assert re.search(r'GOARCH', result_0.stdout), f"stdout should match 'GOARCH'"
    assert re.search(r'.', result_0.stderr), f"stderr should match '.'"

def test_server_edit_content(hugo_site):
    """Test the hugo server command when editing content. We run these tests in parallel so let Hugo decide which port to use. Render to disk so we can check the /public dir."""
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

def test_hugo_static(hugo_site):
    """Test from hugo__static.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('disableKinds = ["taxonomy", "term"]\ndefaultContentLanguage = "en"\ndefaultContentLanguageInSubdir = true\n\n[languages]\n[languages.en]\nlanguageName = "English"\nweight = 1\n[languages.fr]\nlanguageName = "Français"\nweight = 2\n[module]\n[[module.mounts]]\nsource = "static/fr"\ntarget = "static"\nlang = "fr"\n[[module.mounts]]\nsource = "static/en"\ntarget = "static"\nlang = "en"\n')
    (site_dir / "static/en/files/f1.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/en/files/f1.txt").write_text('enf1')
    (site_dir / "static/fr/files/f1.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/fr/files/f1.txt").write_text('frf1')
    (site_dir / "static/fr/files/f2.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/fr/files/f2.txt").write_text('frf2')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.\n\n')

    # Test commands
    result_0 = hugo_site.run("--quiet")
    assert re.search(r'f1.txt', result_0.stdout), f"stdout should match 'f1.txt'"
    assert re.search(r'f2.txt', result_0.stdout), f"stdout should match 'f2.txt'"
    assert re.search(r'enf1', (site_dir / "public/files/f1.txt").read_text()), f"File public/files/f1.txt should contain pattern"
    assert re.search(r'frf2', (site_dir / "public/files/f2.txt").read_text()), f"File public/files/f2.txt should contain pattern"

def test_hugo_static_composite(hugo_site):
    """Test from hugo__static_composite.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('disableKinds = ["taxonomy", "term"]\n[module]\n[[module.mounts]]\nsource = "myfiles/f1.txt"\ntarget = "static/files/f1.txt"\n[[module.mounts]]\nsource = "f3.txt"\ntarget = "static/f3.txt"\n[[module.mounts]]\nsource = "static"\ntarget = "static"')
    (site_dir / "static/files/f2.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "static/files/f2.txt").write_text('f2')
    (site_dir / "myfiles/f1.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "myfiles/f1.txt").write_text('f1')
    (site_dir / "f3.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "f3.txt").write_text('f3')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.\n\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert (site_dir / "public/files/f1.txt").exists(), f"File should exist: public/files/f1.txt"
    assert (site_dir / "public/files/f2.txt").exists(), f"File should exist: public/files/f2.txt"
    assert (site_dir / "public/f3.txt").exists(), f"File should exist: public/f3.txt"

def test_completion(hugo_site):
    """Test the completion commands."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("completion -h")
    assert re.search(r'Generate the autocompletion script for hugo for the specified shell.', result_0.stdout), f"stdout should match 'Generate the autocompletion script for hugo for the specified shell.'"

def test_new_content(hugo_site):
    """Test from new_content.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text("disableKinds = ['home','rss','section','sitemap','taxonomy','term']\n[frontmatter]\ndate = [':filename', ':default']\npublishDate = [':filename', ':default']")
    (site_dir / "issue-12599/layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "issue-12599/layouts/all.html").write_text('DATE _{{ .Date.Format "2006-01-02" }}_\nSLUG _{{ .Slug }}_\nTITLE _{{ .Title }}_\n')

    # Test commands
    result_0 = hugo_site.run("new site myblog")
    result_1 = hugo_site.run("new content --kind post post/first-post.md")
    assert (site_dir / "resources").exists(), f"Path should exist: resources"
    assert re.search(r'draft = true', (site_dir / "content/post/first-post.md").read_text()), f"File content/post/first-post.md should contain pattern"
    result_4 = hugo_site.run("new site --format toml --force issue-12599")
    result_5 = hugo_site.run("new content content/s1/2099-12-31-p1.md")
    result_6 = hugo_site.run("-DF")
    assert re.search(r'DATE _2099-12-31_', (site_dir / "public/s1/p1/index.html").read_text()), f"File public/s1/p1/index.html should contain pattern"
    assert re.search(r'SLUG _p1_', (site_dir / "public/s1/p1/index.html").read_text()), f"File public/s1/p1/index.html should contain pattern"
    assert re.search(r'TITLE _2099 12 31 P1_', (site_dir / "public/s1/p1/index.html").read_text()), f"File public/s1/p1/index.html should contain pattern"

def test_convert(hugo_site):
    """Test the convert commands."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "http://example.org/"')
    (site_dir / "content/mytoml.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/mytoml.md").write_text('+++\ntitle = "TOML"\n+++\nTOML content')
    (site_dir / "content/myjson.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/myjson.md").write_text('{\n  "title": "JSON"\n}\nJSON content')
    (site_dir / "content/myyaml.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/myyaml.md").write_text('---\ntitle: YAML\n---\nYAML content\n')

    # Test commands
    result_0 = hugo_site.run("convert -h")
    assert re.search(r'Convert front matter to another format', result_0.stdout), f"stdout should match 'Convert front matter to another format'"
    result_2 = hugo_site.run("convert toJSON -h")
    assert re.search(r'to use JSON for the front matter', result_2.stdout), f"stdout should match 'to use JSON for the front matter'"
    result_4 = hugo_site.run("convert toTOML -h")
    assert re.search(r'to use TOML for the front matter', result_4.stdout), f"stdout should match 'to use TOML for the front matter'"
    result_6 = hugo_site.run("convert toYAML -h")
    assert re.search(r'to use YAML for the front matter', result_6.stdout), f"stdout should match 'to use YAML for the front matter'"
    result_8 = hugo_site.run("convert toJSON -o myjsoncontent")
    assert re.search(r'processing 3 content files', result_8.stdout), f"stdout should match 'processing 3 content files'"
    assert re.search(r'^{', (site_dir / "myjsoncontent/content/mytoml.md").read_text()), f"File myjsoncontent/content/mytoml.md should contain pattern"
    assert re.search(r'^{', (site_dir / "myjsoncontent/content/myjson.md").read_text()), f"File myjsoncontent/content/myjson.md should contain pattern"
    assert re.search(r'^{', (site_dir / "myjsoncontent/content/myyaml.md").read_text()), f"File myjsoncontent/content/myyaml.md should contain pattern"
    result_13 = hugo_site.run("convert toYAML -o myyamlcontent")
    assert re.search(r'processing 3 content files', result_13.stdout), f"stdout should match 'processing 3 content files'"
    result_15 = hugo_site.run("convert toTOML -o mytomlcontent")
    assert re.search(r'processing 3 content files', result_15.stdout), f"stdout should match 'processing 3 content files'"

def test_hugo_processingstats2(hugo_site):
    """Test from hugo__processingstats2.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "content/posts/post-1/index.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/posts/post-1/index.md").write_text('')
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.com/"')
    (site_dir / "layouts/list.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/list.html").write_text('List.')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Single.\n\n')

    # Test commands
    result_0 = hugo_site.run("")
    assert re.search(r'Pages.*/| 10\\s', result_0.stdout), f"stdout should match 'Pages.*/| 10\\s'"
    assert re.search(r'Non-page files.*/| 2\\s', result_0.stdout), f"stdout should match 'Non-page files.*/| 2\\s'"

def test_hugo_noconfig(hugo_site):
    """Test from hugo__noconfig.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("")
    assert result_0.returncode != 0, "Expected command to fail"
    assert re.search(r'Unable to locate config file or config directory', result_0.stderr), f"stderr should match 'Unable to locate config file or config directory'"
    assert re.search(r'Empty dir', result_0.stdout), f"stdout should match 'Empty dir'"

def test_mod_themesdir(hugo_site):
    """Test from mod__themesdir.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Module"')
    (site_dir / "themes/mytheme/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "themes/mytheme/hugo.toml").write_text('title = "My Theme"\n')

    # Test commands
    result_0 = hugo_site.run("--theme mytheme mod graph")
    assert re.search(r'project mytheme', result_0.stdout), f"stdout should match 'project mytheme'"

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
    assert re.search(r'Home', (site_dir / "newpublic/index.html").read_text()), f"File newpublic/index.html should contain pattern"

def test_server(hugo_site):
    """Test the hugo server command. We run these tests in parallel so let Hugo decide which port to use."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Server Test"\nbaseURL = "https://example.org/"\ndisableKinds = ["taxonomy", "term", "sitemap"]')
    (site_dir / "config/production/params.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "config/production/params.toml").write_text('myenv = "theproduction"')
    (site_dir / "config/development/params.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "config/development/params.toml").write_text('myenv = "thedevelopment"')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('<!DOCTYPE html>\n<body>\nTitle: {{ .Title }}|BaseURL: {{ site.BaseURL }}|ServerPort: {{ site.ServerPort }}|myenv: {{ .Site.Params.myenv }}|Env: {{ hugo.Environment }}|IsServer: {{ hugo.IsServer }}|\n</body>')
    (site_dir / "layouts/404.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/404.html").write_text('custom 404\n')

    # Test commands
    assert (site_dir / "public/index.html").exists(), f"Path should exist: public/index.html"

def test_hugo_path_warnings_issue13164(hugo_site):
    """Test from hugo__path-warnings_issue13164.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text("disableKinds = ['page','rss','section','sitemap','taxonomy','term']")
    (site_dir / "assets/foo.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "assets/foo.txt").write_text('foo')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('A: {{ (resources.Get "foo.txt").RelPermalink }}\nB: {{ (resources.GetMatch "foo.txt").RelPermalink }}\nC: {{ (index (resources.Match "foo.txt") 0).RelPermalink }}\nD: {{ (index (resources.ByType "text") 0).RelPermalink }}')
    (site_dir / "layouts/unused/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/unused/single.html").write_text('{{ .Title }}\n')

    # Test commands
    result_0 = hugo_site.run("--printPathWarnings")
    assert re.search(r'Duplicate target paths', result_0.stderr), f"stderr should match 'Duplicate target paths'"

def test_server_edit_content_with_chinese_tag(hugo_site):
    """Issue 14240."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.com"\ndisableLiveReload = true')
    (site_dir / "layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/all.html").write_text('All. {{ range .Pages }}_{{ .Title }}_{{ end }}$')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('---\ntitle: "P1"\ntags: ["欢迎"]\n---\n')

    # Test commands
    # Build and verify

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
    assert re.search(r'First Post', (site_dir / "content/post/first-post/index.md").read_text()), f"File content/post/first-post/index.md should contain pattern"
    assert re.search(r'Site Lang: en', (site_dir / "content/post/first-post/index.md").read_text()), f"File content/post/first-post/index.md should contain pattern"
    assert re.search(r'Site Lang: no', (site_dir / "content/post/first-post/index.no.md").read_text()), f"File content/post/first-post/index.no.md should contain pattern"
    assert re.search(r'A text file.', (site_dir / "content/post/first-post/file.txt").read_text()), f"File content/post/first-post/file.txt should contain pattern"

def test_mod(hugo_site):
    """Test the hugo mod commands."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Test"\n[module]\n[[module.imports]]\npath="github.com/bep/empty-hugo-module"\n[[module.imports.mounts]]\nsource="README.md"\ntarget="content/_index.md"')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('go 1.19\n\nmodule github.com/gohugoio/testmod')
    (site_dir / "submod/hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "submod/hugo.toml").write_text('title = "Hugo Sub Module"')
    (site_dir / "golden/vendor.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/vendor.txt").write_text('# github.com/bep/empty-hugo-module v1.0.0')
    (site_dir / "golden/go.mod.testsubmod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/go.mod.testsubmod").write_text('module testsubmod\n\ngo ${GOVERSION}\n')

    # Test commands
    result_0 = hugo_site.run("mod graph")
    assert re.search(r'empty-hugo', result_0.stdout), f"stdout should match 'empty-hugo'"
    result_2 = hugo_site.run("mod verify")
    assert re.search(r'.', result_2.stderr), f"stderr should match '.'"
    result_4 = hugo_site.run("mod get -u")
    assert re.search(r'.', result_4.stderr), f"stderr should match '.'"
    result_6 = hugo_site.run("mod get -u ./...")
    assert re.search(r'.', result_6.stderr), f"stderr should match '.'"
    result_8 = hugo_site.run("mod vendor")
    assert re.search(r'.', result_8.stderr), f"stderr should match '.'"
    result_10 = hugo_site.run("mod clean")
    assert re.search(r'.', result_10.stderr), f"stderr should match '.'"
    assert re.search(r'hugo: removed 1 dirs in module cache for \\"github.com/bep/empty-hugo-module\\', result_10.stdout), f"stdout should match 'hugo: removed 1 dirs in module cache for \\"github.com/bep/empty-hugo-module\\'"
    result_13 = hugo_site.run("mod clean --all")
    assert re.search(r'Deleted (2|3)\\d{2} files from module cache\\.', result_13.stdout), f"stdout should match 'Deleted (2|3)\\d{2} files from module cache\\.'"
    result_15 = hugo_site.run("mod init testsubmod")
    result_16 = hugo_site.run("mod get -h")
    assert re.search(r'hugo mod get \\[flags\\] \\[args\\]', result_16.stdout), f"stdout should match 'hugo mod get \\[flags\\] \\[args\\]'"
    result_18 = hugo_site.run("mod get --help")
    assert re.search(r'hugo mod get \\[flags\\] \\[args\\]', result_18.stdout), f"stdout should match 'hugo mod get \\[flags\\] \\[args\\]'"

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

def test_hugo_configdev_env(hugo_site):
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
    assert re.search(r'myparam: dev§', (site_dir / "public/index.html").read_text()), f"File public/index.html should contain pattern"

def test_server_watch_hugo_stats(hugo_site):
    """Test from server__watch_hugo_stats.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Server Test"\nbaseURL = "https://example.org/"\ndisableKinds = ["taxonomy", "term", "sitemap"]\n[module]\n[[module.mounts]]\nsource = "hugo_stats.json"\ntarget = "assets/watching/hugo_stats.json"')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('<body>Home</body>\n')

    # Test commands
    assert (site_dir / "hugo_stats.json").exists(), f"Path should exist: hugo_stats.json"

def test_config(hugo_site):
    """Test the config command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL="https://example.com/"\ntitle="My New Hugo Site"\n')

    # Test commands
    result_0 = hugo_site.run("config -h")
    assert re.search(r'Display site configuration', result_0.stdout), f"stdout should match 'Display site configuration'"
    result_2 = hugo_site.run("config")
    assert re.search(r'baseurl = .https://example.com/', result_2.stdout), f"stdout should match 'baseurl = .https://example.com/'"
    result_4 = hugo_site.run("config --format json")
    assert re.search(r'\\"baseurl\\": \\"https://example.com/\\",', result_4.stdout), f"stdout should match '\\"baseurl\\": \\"https://example.com/\\",'"
    result_6 = hugo_site.run("config mounts -h")
    assert re.search(r'Print the configured file mounts', result_6.stdout), f"stdout should match 'Print the configured file mounts'"
    result_8 = hugo_site.run("config mounts")
    assert re.search(r'\\"source\\": \\"content\\",', result_8.stdout), f"stdout should match '\\"source\\": \\"content\\",'"

def test_hugo_printunusedtemplates(hugo_site):
    """Test from hugo_printunusedtemplates.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('disableKinds = ["taxonomy", "term", "RSS", "sitemap", "robotsTXT", "404", "section", "page"]\nbaseURL = "https://example.org/"')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.')
    (site_dir / "layouts/list.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/list.html").write_text('{{ errorf "unused template: %s" .Kind }}\n')

    # Test commands
    result_0 = hugo_site.run("--printUnusedTemplates")
    assert re.search(r'Template /list.html is unused', result_0.stderr), f"stderr should match 'Template /list.html is unused'"

def test_mod_npm_withexisting(hugo_site):
    """Test mod npm. See https://github.com/gohugoio/hugo/issues/13465"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org/"\n[module]\n[[module.imports]]\npath="github.com/gohugoio/hugoTestModule2"')
    (site_dir / "package.json").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "package.json").write_text('{\n  "comments": {\n    "foo": {\n      "a": "b"\n    }\n  },\n  "devDependencies": {\n    "tailwindcss": "2.2.0"\n  },\n  "name": "mypackage",\n  "version": "1.1.0"\n}')
    (site_dir / "golden/package.json").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/package.json").write_text('{\n  "comments": {\n    "dependencies": {\n      "react-dom": "github.com/gohugoio/hugoTestModule2"\n    },\n    "devDependencies": {\n      "@babel/cli": "github.com/gohugoio/hugoTestModule2",\n      "@babel/core": "github.com/gohugoio/hugoTestModule2",\n      "@babel/preset-env": "github.com/gohugoio/hugoTestModule2",\n      "postcss-cli": "github.com/gohugoio/hugoTestModule2",\n      "tailwindcss": "project"\n    },\n    "foo": {\n      "a": "b"\n    }\n  },\n  "dependencies": {\n    "react-dom": "^16.13.1"\n  },\n  "devDependencies": {\n    "@babel/cli": "7.8.4",\n    "@babel/core": "7.9.0",\n    "@babel/preset-env": "7.9.5",\n    "postcss-cli": "7.1.0",\n    "tailwindcss": "2.2.0"\n  },\n  "name": "mypackage",\n  "version": "1.1.0"\n}')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module github.com/gohugoio/hugoTestModule\ngo 1.20\n')

    # Test commands
    result_0 = hugo_site.run("mod npm pack")

def test_mod_hugodirectsum_tamper(hugo_site):
    """Test from mod__hugodirectsum_tamper.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org"\n[[module.imports]]\npath    = "github.com/bep/hugo-mod-nop"\nversion = "v1.0.0"')
    (site_dir / "layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/all.html").write_text('All.')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module foo\n\ngo 1.24.0')
    (site_dir / "hugo.direct.sum").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.direct.sum").write_text('github.com/bep/hugo-mod-nop v1.0.0 h1:NRDMRPCD+4dw5K8XvaZURvZJCfBMCifkRe6C6x6W4Ix=')

    # Test commands
    result_0 = hugo_site.run("")
    assert result_0.returncode != 0, "Expected command to fail"
    assert re.search(r'checksum mismatch', result_0.stderr), f"stderr should match 'checksum mismatch'"

def test_hugo_printpathwarnings(hugo_site):
    """Test from hugo_printpathwarnings.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('disableKinds = ["taxonomy", "term", "RSS", "sitemap", "robotsTXT", "404", "section"]\nbaseURL = "https://example.org/"')
    (site_dir / "layouts/single.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/single.html").write_text('Single.')
    (site_dir / "layouts/home.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/home.html").write_text('Home.')
    (site_dir / "content/p1.md").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "content/p1.md").write_text('---\ntitle: "P1"\nurl: "/"\n---\n\n')

    # Test commands
    result_0 = hugo_site.run("--printPathWarnings")
    assert re.search(r'Duplicate target paths: .index.html \\(2\\)', result_0.stderr), f"stderr should match 'Duplicate target paths: .index.html \\(2\\)'"

def test_mod_init(hugo_site):
    """Test the hugo init command."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Test"\n[module]\n[[module.imports]]\npath="github.com/bep/empty-hugo-module"')
    (site_dir / "golden/go.mod.testsubmod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/go.mod.testsubmod").write_text('module testsubmod\n\ngo ${GOVERSION}')

    # Test commands
    result_0 = hugo_site.run("mod init testsubmod")

def test_mod_tamper_gosum(hugo_site):
    """We're not testing Go's security here, so we just edit the go.sum and verifies that the build fails."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('baseURL = "https://example.org"\n[[module.imports]]\npath    = "github.com/bep/hugo-mod-nop"')
    (site_dir / "layouts/all.html").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "layouts/all.html").write_text('All.')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('module foo\n\ngo 1.24.0\n\nrequire github.com/bep/hugo-mod-nop v1.0.0 // indirect')
    (site_dir / "go.sum").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.sum").write_text('github.com/bep/hugo-mod-nop v1.0.0 h1:NRDMRPCD+4dw5K8XvaZURvZJCfBMCifkRe6C6x6W4II=\ngithub.com/bep/hugo-mod-nop v1.0.0/go.mod h1:6cqjOCVJHP6+aQ+5IYvaS9j8BfIVksAct4xzl9OnmIX=')

    # Test commands
    result_0 = hugo_site.run("")
    assert result_0.returncode != 0, "Expected command to fail"
    assert re.search(r'checksum mismatch', result_0.stderr), f"stderr should match 'checksum mismatch'"

def test_commands_errors(hugo_site):
    """Testing various error situations."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("mods")
    assert result_0.returncode != 0, "Expected command to fail"
    assert re.search(r'unknown command "mods" for "hugo', result_0.stderr), f"stderr should match 'unknown command "mods" for "hugo'"
    assert re.search(r'Did you mean this\\?', result_0.stderr), f"stderr should match 'Did you mean this\\?'"
    result_4 = hugo_site.run("mod clea")
    assert result_4.returncode != 0, "Expected command to fail"
    assert re.search(r'Did you mean this\\?', result_4.stderr), f"stderr should match 'Did you mean this\\?'"
    assert re.search(r'clean', result_4.stderr), f"stderr should match 'clean'"
    result_8 = hugo_site.run("mod foo")
    assert result_8.returncode != 0, "Expected command to fail"
    assert re.search(r'unknown command "foo" for "hugo mod', result_8.stderr), f"stderr should match 'unknown command "foo" for "hugo mod'"

def test_gen(hugo_site):
    """Test the gen commands."""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    pass  # No files to create

    # Test commands
    result_0 = hugo_site.run("gen -h")
    assert re.search(r"Generate documentation for your project using Hugo''s documentation engine, including syntax highlighting for various programming languages\\.", result_0.stdout), f"stdout should match "Generate documentation for your project using Hugo''s documentation engine, including syntax highlighting for various programming languages\\.""
    result_2 = hugo_site.run("gen doc --dir clidocs")
    result_3 = hugo_site.run("gen man -h")
    assert re.search(r'up-to-date man pages', result_3.stdout), f"stdout should match 'up-to-date man pages'"
    result_5 = hugo_site.run("gen man --dir manpages")
    result_6 = hugo_site.run("gen chromastyles -h")
    assert re.search(r'Generate CSS stylesheet for the Chroma code highlighter', result_6.stdout), f"stdout should match 'Generate CSS stylesheet for the Chroma code highlighter'"
    result_8 = hugo_site.run("gen chromastyles --style monokai")
    assert re.search(r'Generated using: hugo gen chromastyles --style monokai', result_8.stdout), f"stdout should match 'Generated using: hugo gen chromastyles --style monokai'"
    result_10 = hugo_site.run("gen chromastyles --style __invalid_style__")
    assert result_10.returncode != 0, "Expected command to fail"
    assert re.search(r'invalid style: __invalid_style__', result_10.stderr), f"stderr should match 'invalid style: __invalid_style__'"
    result_13 = hugo_site.run("gen chromastyles --style monokai")
    assert re.search(r'{ }', result_13.stdout), f"stdout should match '{ }'"
    result_15 = hugo_site.run("gen chromastyles --omitEmpty --style monokai --logLevel info")
    assert re.search(r'deprecated: --omitEmpty was deprecated', result_15.stderr), f"stderr should match 'deprecated: --omitEmpty was deprecated'"
    result_17 = hugo_site.run("gen chromastyles --style monokai")
    assert re.search(r'GenericSubheading', result_17.stdout), f"stdout should match 'GenericSubheading'"
    result_19 = hugo_site.run("gen chromastyles --omitClassComments --style monokai")
    assert re.search(r'GenericSubheading', result_19.stdout), f"stdout should match 'GenericSubheading'"

def test_mod_vendor(hugo_site):
    """Test from mod_vendor.txt"""
    import re
    site_dir = hugo_site.site_dir

    # Setup files
    (site_dir / "hugo.toml").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "hugo.toml").write_text('title = "Hugo Modules Test"\n[module]\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withconfigtoml"\n[[module.imports]]\npath="github.com/gohugoio/hugo-mod-integrationtests/withhugotoml"')
    (site_dir / "go.mod").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "go.mod").write_text('go 1.19\n\nmodule github.com/gohugoio/testmod\n\nrequire (\n    github.com/gohugoio/hugo-mod-integrationtests/withconfigtoml v1.0.0 \n    github.com/gohugoio/hugo-mod-integrationtests/withhugotoml v1.0.0\n)\n')
    (site_dir / "golden/vendor.txt").parent.mkdir(parents=True, exist_ok=True)
    (site_dir / "golden/vendor.txt").write_text('# github.com/gohugoio/hugo-mod-integrationtests/withconfigtoml v1.0.0\n# github.com/gohugoio/hugo-mod-integrationtests/withhugotoml v1.0.0\n')

    # Test commands
    result_0 = hugo_site.run("mod vendor")
    assert re.search(r'config.toml', result_0.stdout), f"stdout should match 'config.toml'"
    assert re.search(r'hugo.toml', result_0.stdout), f"stdout should match 'hugo.toml'"
