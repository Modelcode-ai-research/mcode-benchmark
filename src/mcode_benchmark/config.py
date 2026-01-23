"""
Configuration and resource discovery for MCode Benchmark.

Handles locating the root directory containing dataset/, templates/, agents.yml, etc.
"""

import os
import sys
from pathlib import Path
from typing import Optional


class MCodeConfig:
    """Configuration for MCode Benchmark with resource discovery."""

    def __init__(self, root_dir: Optional[Path] = None):
        """
        Initialize configuration with optional explicit root directory.

        Args:
            root_dir: Explicit path to the mcode-benchmark root directory.
                     If None, will auto-detect from current working directory.
        """
        if root_dir is not None:
            self._root_dir = Path(root_dir).resolve()
        else:
            self._root_dir = self._auto_detect_root()

        self._validate()

    def _auto_detect_root(self) -> Path:
        """Auto-detect the mcode-benchmark root directory."""
        # First, try current working directory
        cwd = Path.cwd()
        if self._is_valid_root(cwd):
            return cwd

        # Try parent directories (up to 5 levels)
        current = cwd
        for _ in range(5):
            parent = current.parent
            if parent == current:  # Reached filesystem root
                break
            if self._is_valid_root(parent):
                return parent
            current = parent

        # Fallback to current directory with a warning
        return cwd

    def _is_valid_root(self, path: Path) -> bool:
        """Check if a path is a valid mcode-benchmark root directory."""
        required_dirs = ["dataset", "templates"]
        required_files = ["agents.yml"]

        for d in required_dirs:
            if not (path / d).is_dir():
                return False

        for f in required_files:
            if not (path / f).is_file():
                return False

        return True

    def _validate(self) -> None:
        """Validate that required resources exist."""
        if not self._is_valid_root(self._root_dir):
            missing = []
            if not (self._root_dir / "dataset").is_dir():
                missing.append("dataset/")
            if not (self._root_dir / "templates").is_dir():
                missing.append("templates/")
            if not (self._root_dir / "agents.yml").is_file():
                missing.append("agents.yml")

            print(
                f"Warning: Root directory '{self._root_dir}' is missing: {', '.join(missing)}",
                file=sys.stderr,
            )
            print(
                "Run mcode-bench from the repository root or use --root-dir to specify the path.",
                file=sys.stderr,
            )

    @property
    def root_dir(self) -> Path:
        """Root directory of mcode-benchmark."""
        return self._root_dir

    @property
    def dataset_dir(self) -> Path:
        """Path to the dataset/ directory."""
        return self._root_dir / "dataset"

    @property
    def templates_dir(self) -> Path:
        """Path to the templates/ directory."""
        return self._root_dir / "templates"

    @property
    def experiments_dir(self) -> Path:
        """Path to the experiments/ directory."""
        path = self._root_dir / "experiments"
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def results_dir(self) -> Path:
        """Path to the results/ directory."""
        path = self._root_dir / "results"
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def logs_dir(self) -> Path:
        """Path to the logs/ directory."""
        path = self._root_dir / "logs"
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def agents_config_path(self) -> Path:
        """Path to agents.yml configuration file."""
        return self._root_dir / "agents.yml"

    def get_config_path(self, config_file: str = "config.toml") -> Path:
        """Get path to a config file."""
        return self._root_dir / config_file


def load_env(root_dir: Path) -> None:
    """Load .env file if it exists."""
    env_file = root_dir / ".env"
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    os.environ[key.strip()] = value.strip().strip('"').strip("'")


# Global config instance (set by CLI or can be initialized manually)
_config: Optional[MCodeConfig] = None


def get_config() -> MCodeConfig:
    """Get the global MCode configuration instance."""
    global _config
    if _config is None:
        _config = MCodeConfig()
    return _config


def set_config(config: MCodeConfig) -> None:
    """Set the global MCode configuration instance."""
    global _config
    _config = config


def init_config(root_dir: Optional[Path] = None) -> MCodeConfig:
    """Initialize and set the global configuration."""
    config = MCodeConfig(root_dir)
    set_config(config)
    return config
