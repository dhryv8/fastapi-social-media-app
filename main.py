from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
    
templates = Jinja2Templates(directory="templates") 

posts: list[dict] = [
    {
        "id": 1,
        "title": "First post",
        "content": "This is my first post.",
        "author": "Jane Doe",
        "published": True
    },
    {
        "id": 2,
        "title": "Second post",
        "content": "Here is another example post.",
        "author": "John Smith",
        "published": False
    }
]

@app.get("/", include_in_schema=False , name = "home") 
@app.get("/posts", include_in_schema=False, name = "posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "Home"})

@app.get("/api/posts")
def get_posts():
    return posts