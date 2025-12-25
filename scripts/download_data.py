"""Download SkillCorner Open Data for Analytics Cup.

Requires git-lfs installed:
    brew install git-lfs
    git lfs install

The tracking data uses Git LFS, so we clone the repo instead of downloading files.
"""

import subprocess
from pathlib import Path

REPO_URL = "https://github.com/SkillCorner/opendata.git"
DATA_DIR = Path(__file__).parent.parent.parent / "skillcorner_opendata"


def main():
    if DATA_DIR.exists():
        print(f"Data already exists at {DATA_DIR}")
        print("To re-download, delete the folder and run again.")
        return

    # Check git-lfs is installed
    try:
        subprocess.run(["git", "lfs", "version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("git-lfs not installed. Run:")
        print("  brew install git-lfs")
        print("  git lfs install")
        return

    print(f"Cloning SkillCorner Open Data to {DATA_DIR}...")
    print("This may take a few minutes (tracking data is ~900MB)")

    subprocess.run(
        ["git", "clone", REPO_URL, str(DATA_DIR)],
        check=True,
    )

    print("\nDone! Data structure:")
    print(f"  {DATA_DIR}/data/matches.json - match index")
    print(f"  {DATA_DIR}/data/matches/{{id}}/ - per-match data")
    print(f"  {DATA_DIR}/data/aggregates/ - physical data")


if __name__ == "__main__":
    main()
