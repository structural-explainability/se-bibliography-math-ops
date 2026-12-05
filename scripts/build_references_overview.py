"""Optional local entry point; all generation logic belongs to se-bibliography."""
from se_bibliography.cli import main

if __name__ == "__main__":
    raise SystemExit(main(["summary"]))
