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
        "--cli-path",
        action="store",
        default=None,
        help="Path to CLI binary to test. Defaults to TypeScript implementation.",
    )
    parser.addoption(
        "--fast",
        action="store_true",
        default=False,
        help="Skip some scenes for faster testing.",
    )


@pytest.fixture
def cli_path(request) -> Optional[str]:
    """Get the CLI path from command line options."""
    return request.config.getoption("--cli-path")


@pytest.fixture
def basic_scene(cli_path) -> Generator[BasicScene, None, None]:
    """
    Fixture that provides a BasicScene.
    
    Usage:
        def test_something(basic_scene):
            basic_scene.repo.run_cli_command(["branch", "create", "a", "-m", "a"])
            assert basic_scene.repo.current_branch_name() == "a"
    """
    scene = BasicScene(cli_path)
    scene.setup()
    yield scene
    scene.cleanup()


@pytest.fixture
def trailing_prod_scene(cli_path) -> Generator[TrailingProdScene, None, None]:
    """
    Fixture that provides a TrailingProdScene.
    
    This is a more complex scene with multiple branches.
    """
    scene = TrailingProdScene(cli_path)
    scene.setup()
    yield scene
    scene.cleanup()


def _create_scene_fixtures(fast_mode: bool, cli_path: Optional[str]):
    """Create scene instances for parameterization."""
    scenes = []
    if not fast_mode:
        scenes.append(BasicScene(cli_path))
    scenes.append(TrailingProdScene(cli_path))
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
        cli_path = metafunc.config.getoption("--cli-path")

        scenes = _create_scene_fixtures(fast_mode, cli_path)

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

