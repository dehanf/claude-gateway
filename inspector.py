import json
from fastapi import Request


def inspect_request(request: Request, body: dict):
    print("\n========== INCOMING REQUEST ==========")

    print("\n--- METHOD AND PATH ---")
    print(request.method, request.url.path)

    print("\n--- HEADERS ---")
    for key, value in request.headers.items():
        if key.lower() in {
            "content-type",
            "anthropic-version",
            "anthropic-beta",
            "x-claude-code-request-class"
        }:
            print(f"{key}: {value}")

    print("\n--- BODY FIELDS ---")
    print(list(body.keys()))

    print("\n--- REQUEST BODY ---")
    print(json.dumps(body, indent=4))