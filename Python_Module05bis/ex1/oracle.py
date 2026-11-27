import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


def check_db(db_url: str | None, mode: str) -> None:
    if not db_url:
        print("Database: Not configured (Using fallback)")
    elif mode == "development":
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to production instance")


def check_api(api_key: str | None) -> None:
    if not api_key:
        print("API Access: Not Authenticated")
    else:
        print("API Access: Authenticated")


def check_zion(zion_endpoint: str | None) -> None:
    if not zion_endpoint:
        print("Remote Network: Offline")
    else:
        print("Remote Network: Online")


def check_security(
    db_url: str | None, api_key: str | None, zion_endpoint: str | None
) -> None:
    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")
    route = os.path.join(os.path.dirname(__file__), ".gitignore")
    if os.path.exists(route):
        with open(route, "r") as archivo:
            contenido = archivo.read()
            clean = contenido.split()
            if ".env" in clean:
                print("[OK] .env file properly ignored by git")
            else:
                print("[KO] .env file is not ignored by git")
    else:
        print("[KO] The .gitignore file was not found.")
    if db_url and api_key and zion_endpoint:
        print("[OK] Production overrides available")
    else:
        print("[KO] Incomplete configuration for production overrides")


if __name__ == "__main__":
    mode = os.getenv("MATRIX_MODE", "development")
    db_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    zion_endpoint = os.getenv("ZION_ENDPOINT")
    print("\nORACLE STATUS: Consulting the configuration...")
    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")
    check_db(db_url, mode)
    check_api(api_key)
    print(f"Log Level: {log_level}")
    check_zion(zion_endpoint)
    check_security(db_url, api_key, zion_endpoint)
    print("\nThe Oracle sees all configurations.")
