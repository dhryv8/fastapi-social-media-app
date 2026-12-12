from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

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

@app.get("/", response_class=HTMLResponse, include_in_schema=False) 
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1>{posts[0]['title']}</h1>"

@app.get("/api/posts")
def get_posts():
    return posts