# builder/main.py
import argparse
import sys
from .template import create_project_structure, get_backend_name

def main():
    parser = argparse.ArgumentParser(
        prog="create-fastapi-app",
        description="FastAPI template generator",
        add_help=True
    )

    # only allow --help
    args, unknown = parser.parse_known_args()

    if unknown:
        print("❌ No argument available like that:", " ".join(unknown))
        sys.exit(1)

    backend_name = get_backend_name()

    if not backend_name:
        print("Project name cannot be empty ❌")
        return

    create_project_structure(backend_name)