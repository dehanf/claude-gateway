from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from inspector import inspect_request

app = FastAPI()

@app.post("/v1/messages")
async def receive_message(request: Request):
    body = await request.json()

    inspect_request(request,body)

    return JSONResponse(
        status_code=400,
        content={
        "type": "error",
        "error": {
            "type": "invalid_request",
            "message": "Invalid request body"
        }
        }
    )