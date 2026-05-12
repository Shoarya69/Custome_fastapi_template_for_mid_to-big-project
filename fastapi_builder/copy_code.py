from pathlib import Path
import shutil

BASE_DIR = Path(__file__).parent  # ye file jaha hai (fastapi_builder)

def copy_feature_folder(feature_name, backend_name):

    source = BASE_DIR / "source" / feature_name
    destination = Path(backend_name) / feature_name

    if not source.exists():
        print(f"{feature_name} template not found ❌")
        return

    shutil.copytree(source, destination, dirs_exist_ok=True)
    print(f"{feature_name} feature added ✅")