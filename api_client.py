
"""HTTP client for the World Happiness backend."""

import os

import requests


BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "",
).strip().rstrip("/")

if not BACKEND_URL:
    raise RuntimeError(
        "BACKEND_URL environment variable must be set."
    )
    

def check_health():
    """Check whether the backend is available."""

    try:
        response = requests.get(
            f"{BACKEND_URL}/health",
            timeout=5,
        )

        return (
            response.status_code == 200
            and response.json() == {"status": "ok"}
        )

    except (requests.RequestException, ValueError):
        return False


def analyze_csv(filename, file_content):
    """Upload a CSV file and receive EDA results."""

    try:
        response = requests.post(
            f"{BACKEND_URL}/predict",
            files={
                "file": (
                    filename,
                    file_content,
                    "text/csv",
                )
            },
            timeout=60,
        )

        if response.status_code == 422:
            try:
                detail = response.json().get(
                    "detail",
                    "Invalid CSV file.",
                )
            except ValueError:
                detail = "Invalid CSV file."

            raise ValueError(str(detail))

        response.raise_for_status()

    except requests.exceptions.Timeout as exc:
        raise RuntimeError(
            "The backend request timed out."
        ) from exc

    except requests.exceptions.ConnectionError as exc:
        raise RuntimeError(
            "Cannot connect to the backend. "
            "Please check whether it is running."
        ) from exc

    except requests.RequestException as exc:
        raise RuntimeError(
            f"Backend request failed: {exc}"
        ) from exc

    try:
        return response.json()

    except ValueError as exc:
        raise RuntimeError(
            "The backend returned an invalid JSON response."
        ) from exc
