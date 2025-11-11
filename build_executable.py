"""Script utilitário para gerar um executável Windows com o PyInstaller."""
from __future__ import annotations

from pathlib import Path
from typing import Callable, Sequence


def _ensure_pyinstaller() -> Callable[[Sequence[str]], None]:
    try:
        from PyInstaller.__main__ import run as pyinstaller_run  # type: ignore
    except ModuleNotFoundError as exc:  # pragma: no cover - feedback amigável para o usuário
        raise SystemExit(
            "PyInstaller não está instalado. Execute 'pip install pyinstaller' antes de gerar o executável."
        ) from exc
    return pyinstaller_run


def build_windows_executable() -> None:
    """Gera o executável do aplicativo utilizando o PyInstaller."""

    pyinstaller_run = _ensure_pyinstaller()

    project_root = Path(__file__).resolve().parent
    entrypoint = project_root / "run_app.py"
    dist_dir = project_root / "dist"
    build_dir = project_root / "build" / "pyinstaller"

    dist_dir.mkdir(exist_ok=True)
    build_dir.mkdir(parents=True, exist_ok=True)

    pyinstaller_args = [
        str(entrypoint),
        "--name=SassySquareManager",
        "--noconsole",
        "--windowed",
        f"--distpath={dist_dir}",
        f"--workpath={build_dir}",
        f"--specpath={build_dir}",
        "--clean",
    ]

    pyinstaller_run(pyinstaller_args)


if __name__ == "__main__":
    build_windows_executable()
