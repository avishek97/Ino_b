from pathlib import Path
import argparse
import os
import uvicorn
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--uat", action="store_true")
    parser.add_argument("--prod", action="store_true")

    args = parser.parse_args()

    environments = {
        "uat": args.uat,
        "prod": args.prod
    }

    selected = [
        name for name, enabled in environments.items() if enabled
    ]

    if len(selected) != 1:
        parser.error("Specify exactly one environment")

    environment = selected[0]

    # Map environment to its corresponding file
    env_files = {
        "uat": ".uat.env",
        "prod": ".prod.env"
    }

    # Resolve the selected file
    env_file_path = BASE_DIR / env_files[environment]

    if not env_file_path.exists():
        raise FileNotFoundError(
            f"Environment file not found: {env_file_path}"
        )

    load_dotenv(env_file_path, override=True)

    # Ensure CLI environment takes precedence
    os.environ["APP_ENV"] = environment

    print(f"Starting in {environment} mode")

    uvicorn.run(
        "main:app",
        host="127.0.0.1" if environment != "prod" else "0.0.0.0",
        port=8000,
        reload=environment != "prod"
    )


if __name__ == "__main__":
    main()