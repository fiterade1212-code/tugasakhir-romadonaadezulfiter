from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.routers.chat import router as chat_router
from app.routers.history import router as history_router

app = FastAPI(
    title="Smart Campus Assistant API",
    version="1.0.0",
    description="Backend NLP untuk Chatbot Kampus"
)

# Folder template HTML
templates = Jinja2Templates(directory="app/templates")

# Router
app.include_router(chat_router)
app.include_router(history_router)

# Halaman Website
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    try:
        return templates.TemplateResponse(
    request=request,
    name="index.html"
)
    except Exception as e:
        return HTMLResponse(
            f"<h1>Error</h1><pre>{repr(e)}</pre>",
            status_code=500
        )