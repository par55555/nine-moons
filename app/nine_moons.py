"""Nine Moons desktop launcher. Opens the game in a native window (no browser needed)."""
import pathlib
import sys

import webview  # pip install pywebview


def resource(name: str) -> pathlib.Path:
    # PyInstaller unpacks bundled files to sys._MEIPASS; otherwise use this folder.
    if hasattr(sys, "_MEIPASS"):
        return pathlib.Path(sys._MEIPASS) / name
    return pathlib.Path(__file__).resolve().parent.parent / name


def storage_dir() -> pathlib.Path:
    home = pathlib.Path.home()
    base = home / "Library" / "Application Support" if sys.platform == "darwin" else home / ".local" / "share"
    path = base / "Nine Moons"
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    webview.create_window(
        "Nine Moons",
        resource("index.html").as_uri(),
        width=1340,
        height=880,
        min_size=(1000, 700),
        background_color="#0a0f2c",
    )
    # private_mode=False keeps settings and your best moon between launches.
    webview.start(private_mode=False, storage_path=str(storage_dir()))


if __name__ == "__main__":
    main()
