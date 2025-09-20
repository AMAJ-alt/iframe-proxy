import os

from dotenv import load_dotenv
from fastapi import FastAPI, Request, Response
import httpx

load_dotenv()
app = FastAPI()

TARGET_BASE = os.getenv("TARGET_BASE")
if not TARGET_BASE:
    raise ValueError("Environment variable TARGET_BASE is not set")


@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy(request: Request, path: str):
    url = f"{TARGET_BASE}/{path}"

    body = await request.body()

    async with httpx.AsyncClient(follow_redirects=True) as client:
        resp = await client.request(
            request.method,
            url,
            headers={k: v for k, v in request.headers.items() if k.lower() != "host"},
            content=body,
        )

    excluded_headers = [
        "x-frame-options",
        "content-security-policy",
        "strict-transport-security",
        "content-encoding"
    ]
    headers = {k: v for k, v in resp.headers.items() if k.lower() not in excluded_headers}

    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers={k: v for k, v in headers.items()},
        media_type=resp.headers.get("content-type")
    )
