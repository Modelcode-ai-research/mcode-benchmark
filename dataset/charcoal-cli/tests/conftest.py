"""
Pytest configuration and fixtures.

This module provides fixtures that mirror the TypeScript test infrastructure,
allowing tests to run against either the TypeScript or Python CLI implementation.
"""

import os
import pytest
from typing import Generator, Optional

from tests.lib.scenes import BasicScene, TrailingProdScene, get_all_scenes


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--work-dir",
        action="store",
        required=True,
        help="Working directory for the CLI (e.g., /workspace/src or /workspace/dst)",
    )
    parser.addoption(
        "--run-cmd",
        action="store",
        required=True,
        help="Command to run the CLI (e.g., 'node apps/cli/dist/src/index.js' or 'python3 __main__.py')",
    )
    parser.addoption(
        "--fast",
        action="store_true",
        default=False,
        help="Skip some scenes for faster testing.",
    )


@pytest.fixture
def work_dir(request) -> str:
    """Get the working directory."""
    return request.config.getoption("--work-dir")


@pytest.fixture
def run_cmd(request) -> str:
    """Get the run command."""
    return request.config.getoption("--run-cmd")


@pytest.fixture
def basic_scene(work_dir, run_cmd) -> Generator[BasicScene, None, None]:
    """
    Fixture that provides a BasicScene.

    Usage:
        def test_something(basic_scene):
            basic_scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
            assert basic_scene.repo.current_branch_name() == "a"
    """
    scene = BasicScene(work_dir, run_cmd)
    scene.setup()
    yield scene
    scene.cleanup()


@pytest.fixture
def trailing_prod_scene(work_dir, run_cmd) -> Generator[TrailingProdScene, None, None]:
    """
    Fixture that provides a TrailingProdScene.

    This is a more complex scene with multiple branches.
    """
    scene = TrailingProdScene(work_dir, run_cmd)
    scene.setup()
    yield scene
    scene.cleanup()


def _create_scene_fixtures(fast_mode: bool, work_dir: str, run_cmd: str):
    """Create scene instances for parameterization."""
    scenes = []
    if not fast_mode:
        scenes.append(BasicScene(work_dir, run_cmd))
    scenes.append(TrailingProdScene(work_dir, run_cmd))
    return scenes


def pytest_generate_tests(metafunc):
    """
    Generate test variants for each scene.

    This mimics the TypeScript pattern of:
        for (const scene of allScenes) {
            describe(`(${scene}): ...`, function() { ... })
        }

    If a test function has a parameter named 'scene', it will be
    parameterized to run against all scenes.
    """
    if "scene" in metafunc.fixturenames:
        # Check if FAST mode is enabled
        fast_mode = (
            metafunc.config.getoption("--fast") or
            os.environ.get("FAST")
        )
        work_dir = metafunc.config.getoption("--work-dir")
        run_cmd = metafunc.config.getoption("--run-cmd")

        scenes = _create_scene_fixtures(fast_mode, work_dir, run_cmd)

        # Use indirect=True so pytest calls the scene fixture with each value
        metafunc.parametrize(
            "scene",
            scenes,
            ids=[str(s) for s in scenes],
            indirect=True,
        )


@pytest.fixture
def scene(request) -> Generator:
    """
    Fixture for parameterized scenes.

    Used with pytest_generate_tests to run tests against multiple scenes.
    The scene is passed via request.param when indirect=True.
    """
    scene_instance = request.param
    scene_instance.setup()
    yield scene_instance
    scene_instance.cleanup()

