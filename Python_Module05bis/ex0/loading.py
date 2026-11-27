import importlib

if __name__ == "__main__":
    print("\nREAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:\n")
    try:
        pandas = importlib.import_module("pandas")
        print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
    except ImportError:
        print("[KO] pandas")
    try:
        numpy = importlib.import_module("numpy")
        print(f"[OK] numpy ({numpy.__version__}) "
              "- Numerical computation ready")
    except ImportError:
        print("[KO] numpy")
    try:
        pandas = importlib.import_module("pandas")
        numpy = importlib.import_module("numpy")
        print("\npip vs Poetry:")
        print("requirements.txt declares what to install; "
              "pip resolves it at install time.")
        print("pyproject.toml declares the same constraints, "
              "and Poetry pins the resolved")
        print("versions in poetry.lock so every install is identical.")
        print("\nAll reagents present and accounted for.")
    except ImportError:
        print("\nCommand: pip install -r requirements.txt")
        print("Command: poetry install")
