"""
Pytest configuration for Hugo CLI tests.
"""

import pytest
import subprocess
import tempfile
import shlex
import shutil
from pathlib import Path


def pytest_addoption(parser):
    parser.addoption("--work-dir", required=True, help="Working directory with hugo binary")
    parser.addoption("--run-cmd", required=True, help="Command to run hugo")


@pytest.fixture
def work_dir(request):
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture
def run_cmd(request):
    return shlex.split(request.config.getoption("--run-cmd"))


@pytest.fixture
def hugo_runner(work_dir, run_cmd):
    """
    Returns a function to run hugo with given arguments.
    """
    def runner(args: list = None, cwd: str = None, input_data: str = None):
        full_cmd = run_cmd.copy()
        if args:
            full_cmd.extend(args)

        run_cwd = cwd if cwd else work_dir

        result = subprocess.run(
            full_cmd,
            capture_output=True,
            text=True,
            cwd=run_cwd,
            input=input_data,
            timeout=60
        )

        return result

    return runner


@pytest.fixture
def hugo_site(work_dir, run_cmd, tmp_path):
    """
    Creates a temporary Hugo site for testing.
    Returns a context manager that provides the site path and a runner function.
    """
    class HugoSite:
        def __init__(self, site_path):
            self.path = site_path
            self.site_dir = site_path  # Alias for generated tests
            self.content_dir = site_path / "content"
            self.layouts_dir = site_path / "layouts"
            self.public_dir = site_path / "public"
            self.config_file = site_path / "hugo.toml"

        def create_content(self, filename: str, content: str):
            """Create a content file (e.g., 'posts/hello.md')"""
            filepath = self.content_dir / filename
            filepath.parent.mkdir(parents=True, exist_ok=True)
            filepath.write_text(content)
            return filepath

        def create_layout(self, filename: str, content: str):
            """Create a layout template file"""
            filepath = self.layouts_dir / filename
            filepath.parent.mkdir(parents=True, exist_ok=True)
            filepath.write_text(content)
            return filepath

        def create_config(self, content: str):
            """Create hugo.toml config file"""
            self.config_file.write_text(content)
            return self.config_file

        def run(self, args=None, input_data: str = None):
            """Run hugo command in this site directory.

            Args:
                args: Command arguments - can be a string (space-separated) or list
                input_data: Data to pass to stdin
            """
            # Resolve relative paths in run_cmd against work_dir
            full_cmd = []
            for part in run_cmd:
                if part.startswith('./') or part.startswith('../'):
                    # Resolve relative paths against work_dir
                    full_cmd.append(str(work_dir / part))
                else:
                    full_cmd.append(part)

            if args:
                if isinstance(args, str):
                    # Split string args, handling empty string case
                    if args.strip():
                        full_cmd.extend(shlex.split(args))
                else:
                    full_cmd.extend(args)

            result = subprocess.run(
                full_cmd,
                capture_output=True,
                text=True,
                cwd=self.path,
                input=input_data,
                timeout=60
            )
            return result

        def build(self):
            """Build the site"""
            return self.run()

        def get_public_file(self, filename: str) -> str:
            """Read a file from the public directory"""
            filepath = self.public_dir / filename
            if filepath.exists():
                return filepath.read_text()
            return None

    # Create site directory structure
    site_path = tmp_path / "hugo-site"
    site_path.mkdir()
    (site_path / "content").mkdir()
    (site_path / "layouts").mkdir()
    (site_path / "layouts" / "_default").mkdir()

    return HugoSite(site_path)

