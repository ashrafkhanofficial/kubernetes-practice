from fastapi import FastAPI, Form, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
async def read_form(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "message": "", "username": ""})

@app.post("/submit")
async def submit_form(request: Request, username: str = Form(...)):
    welcome_message = f"Welcome, {username}!"
    return templates.TemplateResponse("index.html", {"request": request, "message": welcome_message, "username": username})
