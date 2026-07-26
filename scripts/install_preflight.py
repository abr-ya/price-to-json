"""Preview dependency downloads before running pip install.

The helper uses pip's dry-run report for an accurate resolved package list, then
tries to estimate wheel sizes from package URLs with HTTP HEAD requests.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

EXTRAS = {
    "dev": ".[dev]",
    "ocr": ".[ocr]",
    "dev+ocr": ".[dev,ocr]",
}


@dataclass(frozen=True)
class PackagePreview:
    name: str
    version: str
    url: str | None
    size_bytes: int | None

    @property
    def size_label(self) -> str:
        if self.size_bytes is None:
            return "unknown"
        return format_bytes(self.size_bytes)


def format_bytes(value: int) -> str:
    units = ["B", "KB", "MB", "GB"]
    size = float(value)
    for unit in units:
        if size < 1024 or unit == units[-1]:
            return f"{size:.1f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024
    return f"{size:.1f} GB"


def run_pip_report(target: str, python_bin: str) -> dict[str, object]:
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as report_file:
        report_path = Path(report_file.name)

    command = [
        python_bin,
        "-m",
        "pip",
        "install",
        "--dry-run",
        "--ignore-installed",
        "--report",
        str(report_path),
        "-e",
        target,
    ]

    try:
        result = subprocess.run(command, check=False, text=True, capture_output=True)
        if result.returncode != 0:
            print(result.stdout, end="")
            print(result.stderr, end="", file=sys.stderr)
            raise SystemExit(result.returncode)
        return json.loads(report_path.read_text(encoding="utf-8"))
    finally:
        report_path.unlink(missing_ok=True)


def get_content_length(url: str | None, timeout: float) -> int | None:
    if not url or url.startswith("file:"):
        return None
    request = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            length = response.headers.get("Content-Length")
    except (OSError, urllib.error.URLError, TimeoutError):
        return None
    if not length:
        return None
    try:
        return int(length)
    except ValueError:
        return None


def parse_preview(report: dict[str, object], timeout: float) -> list[PackagePreview]:
    installs = report.get("install", [])
    if not isinstance(installs, list):
        return []

    previews: list[PackagePreview] = []
    for item in installs:
        if not isinstance(item, dict):
            continue
        metadata = item.get("metadata", {})
        download_info = item.get("download_info", {})
        if not isinstance(metadata, dict) or not isinstance(download_info, dict):
            continue
        name = str(metadata.get("name", "unknown"))
        version = str(metadata.get("version", "unknown"))
        url = download_info.get("url")
        url_text = str(url) if isinstance(url, str) else None
        previews.append(
            PackagePreview(
                name=name,
                version=version,
                url=url_text,
                size_bytes=get_content_length(url_text, timeout),
            )
        )
    return previews


def print_preview(previews: list[PackagePreview]) -> None:
    known_total = sum(package.size_bytes or 0 for package in previews)
    unknown_count = sum(1 for package in previews if package.size_bytes is None)
    sorted_packages = sorted(previews, key=lambda item: item.size_bytes or -1, reverse=True)

    print(f"Packages resolved: {len(previews)}")
    print(f"Known download total: {format_bytes(known_total)}")
    print(f"Packages with unknown size: {unknown_count}")
    print()
    print("Largest packages:")
    for package in sorted_packages[:20]:
        print(f"- {package.name}=={package.version}: {package.size_label}")


def install_target(target: str, python_bin: str) -> int:
    return subprocess.call([python_bin, "-m", "pip", "install", "-e", target])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Preview dependency install size before pip install."
    )
    parser.add_argument(
        "profile",
        choices=sorted(EXTRAS),
        help="Install profile to preview.",
    )
    parser.add_argument(
        "--python",
        default=".venv/bin/python",
        help="Python executable from the project virtual environment.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Timeout in seconds for each wheel size HEAD request.",
    )
    parser.add_argument(
        "--install",
        action="store_true",
        help="Ask for confirmation and run pip install after preview.",
    )
    args = parser.parse_args()

    python_bin = shutil.which(args.python) or args.python
    target = EXTRAS[args.profile]
    report = run_pip_report(target, python_bin)
    previews = parse_preview(report, args.timeout)
    print_preview(previews)

    if not args.install:
        print()
        print("Preview only. Re-run with --install to confirm and install this profile.")
        return 0

    answer = input(f"Install {target}? Type 'yes' to continue: ")
    if answer != "yes":
        print("Cancelled.")
        return 1
    return install_target(target, python_bin)


if __name__ == "__main__":
    raise SystemExit(main())
