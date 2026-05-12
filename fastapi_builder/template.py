import os
import sys
from .file_writer import create_app_file,create_module_file,create_run_file,create_home_html,create_Home_module
from .copy_code import copy_feature_folder
def create_empty_file(path):
    with open(path, "w"):
        pass


def ask_folder(question):
    choice = input(question + " (y/n): ").strip().lower()
    return choice == "y"


def create_package(folder_path,folder,backend_name):
    """
    Creates folder if not exists and adds __init__.py
    """
    
    if folder == "jwt" or folder == "encryption":
        copy_feature_folder(folder,backend_name=backend_name)
    else:
        os.makedirs(folder_path, exist_ok=True)
        create_empty_file(f"{folder_path}/__init__.py")


def get_backend_name():
    return input("Enter backend/project folder name: ").strip()

def create_project_structure(backend_name):

    # root level file
    create_empty_file("run.py")
    create_run_file(backend_name)
    # base backend folder
    os.makedirs(backend_name, exist_ok=True)

    # mandatory folders
    folder_structure = {
        "modules": ["home.py"],
        "schema": ["base.py"],
        "extra": ["utils.py"],
        "database": ["connection.py"],
        "template": ["home.html"]
    }

    for folder, files in folder_structure.items():

        folder_path = f"{backend_name}/{folder}"

        os.makedirs(folder_path, exist_ok=True)

        # create __init__.py in every folder
        create_empty_file(f"{folder_path}/__init__.py")

        # create default files inside folder
        for file in files:
            create_empty_file(f"{folder_path}/{file}")
    # optional folders
    optional_folders = {
        "jwt": ask_folder("Do you want JWT support folder?"),
        "encryption": ask_folder("Do you want encryption/decryption folder?"),
        "graphql": ask_folder("Do you want GraphQL support folder?"),
        "websocket": ask_folder("Do you want WebSocket support folder?"),
        "email": ask_folder("Do you want Email support folder?"),
        "payment": ask_folder("Do you want payment module folder?")
    }

    for folder, should_create in optional_folders.items():
        if should_create:
            create_package(f"{backend_name}/{folder}",folder,backend_name=backend_name)

    # backend level files
    files = [
        "app_create.py",
        "middleware.py",
        "all_secret.py",
        ".gitignore",
        "dependencies.py",
        ".env"
    ]

    for file in files:
        create_empty_file(f"{backend_name}/{file}")
    module_files = f"{backend_name}/modules"
    existing_modules = {"home"}  # already created by default
    i =1
    while True:
        i = i+1
        print("module file creation section:- ")
        module = input(f"Name the module (without .py) ({i}) or 0 to exit: ").strip()
        if not module:
            print("Module name cannot be empty ❌")
            continue
        if module in existing_modules:
            print("This module is already created ⚠️")
            continue
        module_path = f"{module_files}/{module}.py"
        if os.path.exists(module_path):
            print("File already exists in folder ⚠️")
            continue    

        if module == "0":
            break
        create_module_file(module_path=module_path,module_name=module)
        existing_modules.add(module)
    create_Home_module(module_path=f"{module_files}/home.py",module_name="home",backend_name=backend_name)
    create_home_html(f"{backend_name}/template/home.html")
    create_app_file(backend_name=backend_name,modules=existing_modules)

    print("\nProject structure created successfully ✅")


if __name__ == "__main__":

    backend_name = get_backend_name()

    if not backend_name:
        print("Project name cannot be empty ❌")
        sys.exit()
    if os.path.exists(backend_name):
        print("Folder already exists ⚠️ choose another name")
        sys.exit()
    create_project_structure(backend_name)