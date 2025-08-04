from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()
clients = []

@router.websocket("/doctor-status")
async def ws_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            for conn in clients:
                await conn.send_text(f"Doctor status updated: {data}")
    except WebSocketDisconnect:
        clients.remove(websocket)
