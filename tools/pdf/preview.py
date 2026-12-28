#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

subprocess.run(
    [sys.executable, "-m", "zensical_i18n", "build", "--clean"],
    cwd=ROOT,
    check=True,
)
subprocess.run([sys.executable, str(ROOT / "tools/pdf/build.py")], cwd=ROOT, check=True)
os.chdir(ROOT)
os.execv(sys.executable, [sys.executable, "-m", "zensical_i18n", "serve", *sys.argv[1:]])
