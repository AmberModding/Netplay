"""Builds the tunnel for the emulator and packs dist/Netplay.zip. Needs ANDROID_NDK_HOME.

usage: python package.py
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist" / "Netplay"
API = 24
TARGETS = {"arm64": "aarch64-linux-android", "x86_64": "x86_64-linux-android"}


def main():
    ndk = os.environ.get("ANDROID_NDK_HOME") or sys.exit("ANDROID_NDK_HOME is not set")
    clang = next(Path(ndk).glob("toolchains/llvm/prebuilt/*/bin/clang*"), None) or sys.exit(f"no compiler in {ndk}")
    clang = clang.with_name("clang.exe" if os.name == "nt" else "clang")
    for name, target in TARGETS.items():
        subprocess.run([clang, f"--target={target}{API}", "-O2", "-Wall", "-static", "-s",
                        ROOT / "tunnel" / "udptun.c", "-o", ROOT / "pc" / f"udptun-{name}"], check=True)
    shutil.rmtree(ROOT / "dist", ignore_errors=True)
    shutil.copytree(ROOT / "mod", OUT / "ArkMods" / "netplay", ignore=shutil.ignore_patterns("build", "as.predefined"))
    shutil.copytree(ROOT / "pc", OUT / "pc", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.make_archive(str(OUT), "zip", OUT)


if __name__ == "__main__":
    main()
