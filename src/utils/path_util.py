from pathlib import Path


def get_project_root() -> Path:
    """
    Searches upward from the current file to find the project root.
    The project root is identified by the presence of a '.git' directory.
    """
    current_path = Path(__file__).parent
    while current_path.parent != current_path:
        if (current_path / ".git").exists():
            return current_path
        current_path = current_path.parent
    raise FileNotFoundError("Could not find project root. Is this a git repository?")
