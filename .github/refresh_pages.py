"""Rebuild the generated pages: each target's FINDINGS.md and each task's targets/README.md.

    python3 .github/refresh_pages.py

Run from the root of a checkout of the default branch, after records have reached it.
"""
import glob
import os
import subprocess
import sys


def run(*args):
    subprocess.run([sys.executable, '-I', *args], check=True, stdout=subprocess.DEVNULL)


def main():
    for task in sorted(glob.glob(os.path.join('tasks', '*', ''))):
        tools = os.path.join(task, 'tools')
        for target in sorted(glob.glob(os.path.join(task, 'targets', '*', ''))):
            if glob.glob(os.path.join(target, 'findings', '*.json')):
                run(os.path.join(tools, 'render.py'), target.rstrip(os.sep))
        run(os.path.join(tools, 'index.py'), os.path.join(task, 'targets'))


if __name__ == '__main__':
    main()
