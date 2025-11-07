from pathlib import Path
import os
import subprocess
from argparse import ArgumentParser, Namespace
import shutil
import tomli
import tomli_w


def configure_parser(parser: ArgumentParser) -> None:
    parser.set_defaults(run=run)


def setup_uv(extra: list[str]):
    subprocess.run(["uv", "init"] + extra, check=True)
    os.makedirs("src", exist_ok=True)
    shutil.move("./main.py", "src/main.py")


def setup_venv(extra: list[str]):
    subprocess.run(["uv", "venv"] + extra)


def setup_envrc():
    path = Path(".envrc")
    if not path.exists():
        path.write_text("layout uv")


def setup_project_pth():
    version = Path(".python-version").read_text().strip()
    path = Path(f".venv/lib/python{version}/site-packages/project.pth")
    path.write_text(f"{os.getcwd()}/src")


def setup_pyproject_toml():
    with open("pyproject.toml", "rb") as fh:
        pyproject = tomli.load(fh)
    pyproject["tool.black"] = {"line-length": 99}
    pyproject["tool.isort"] = {"profile": "black", "line-length": 99}
    with open("pyproject.toml", "wb") as fh:
        tomli_w.dump(pyproject, fh)


def run(ns: Namespace, extra: list[str]) -> None:
    try:
        setup_uv(extra)
        setup_venv(extra)
        setup_envrc()
        setup_project_pth()
        setup_pyproject_toml()
    except (subprocess.CalledProcessError, FileExistsError):
        pass
