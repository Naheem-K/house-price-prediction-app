from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import FastAPI, Request, Form

app = FastAPI()

templates = Jinja2Templates(directory='template')

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})