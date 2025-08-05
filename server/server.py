import asyncio
import json

import logging
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from starlette.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def event_generator(request: Request):
    """
    Yields server-sent events every second with an incrementing ID.
    The loop breaks if the client disconnects.
    """
    message_id = 0
    while True:
        if await request.is_disconnected():
            print("Client disconnected.")
            break

        message_id += 1
        message_data = {
            "id": message_id,
            "message": f"This is message number {message_id}"
        }

        sse_formatted_message = f"id: {message_id}\ndata: {json.dumps(message_data)}\n\n"

        yield sse_formatted_message
        await asyncio.sleep(1)


@app.post("/sse")
async def sse_endpoint(request: Request):
    body = await request.body()
    logging.warning(str(body))
    return StreamingResponse(event_generator(request), media_type="text/event-stream")


if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
