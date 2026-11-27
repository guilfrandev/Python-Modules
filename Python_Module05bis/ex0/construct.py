import os
import sys
import site

if __name__ == "__main__":
    exist = os.path.exists("lab_env/")
    is_inside = sys.prefix != sys.base_prefix
    if is_inside and exist is True:
        current_python = sys.executable
        split = current_python.split("/")
        virtual_env = split[-3]
        env_path = sys.prefix
        reagent_path = site.getsitepackages()[0]
        print("\nLABORATORY STATUS: The laboratory is sealed \n")
        print(f"Current Python: {current_python}")
        print(f"Virtual Environment: {virtual_env}")
        print(f"Environment Path: {env_path}\n")
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.\n")
        print("Reagent installation path:")
        print(f"{reagent_path}")
    else:
        current_python = sys.executable
        print("\nLABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {current_python}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.\n")
        print("To seal the laboratory, run:")
        print("python -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")
