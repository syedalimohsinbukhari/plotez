"""Created on Dec 23, 2026"""

# Pre-commit hook: a commit that changes the code of an example script must also contain its regenerated image.

import ast
import subprocess
import sys
from pathlib import PurePosixPath


def git(*args: str) -> str:
    """Return the output of a git command."""
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout


def code_changed(script: str) -> bool:
    """Return True unless the staged script differs from the last commit only in comments or formatting."""
    try:
        return ast.dump(ast.parse(git("show", f"HEAD:{script}"))) != ast.dump(ast.parse(git("show", f":{script}")))
    except (subprocess.CalledProcessError, SyntaxError):
        return True  # a new script, or one that cannot be compared


def main() -> None:
    staged = set(git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=AM", "-z").split("\0"))
    scripts = sorted(path for path in staged if PurePosixPath(path).match("examples/*/*.py"))
    stale = [s for s in scripts if str(PurePosixPath(s).with_suffix(".png")) not in staged and code_changed(s)]

    if stale:
        print("ERROR: these example scripts changed, but their images are not part of the commit:", file=sys.stderr)
        for script in stale:
            path = PurePosixPath(script)
            print(
                f"\n  {script}\n"
                f'    python run_examples.py --pattern "{path.parent.name}/{path.name}"\n'
                f"    git add {path.with_suffix('.png')}",
                file=sys.stderr,
            )
        print(
            "\nIf an image is the same after regenerating it, commit with SKIP=check-example-images.", file=sys.stderr
        )
        sys.exit(1)

    print("OK: every changed example script comes with its image.")


if __name__ == "__main__":
    main()
