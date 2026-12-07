from fastapi import FastAPI
from fastapi.responses import HTMLResponse


app = FastAPI()

posts: list[dict] =[
    {
        "id":1,
        "title":"First Post",
        "content":"This is the content of the first post.",
        "author":"John Doe",
        "date":"2023-06-01"
    },
        {
        "id":2,
        "title":"2nd Post",
        "content":"This is the content of the first post.",
        "author":"John Doe",
        "date":"2023-06-01"
    }
]

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse,include_in_schema=False)
def home():
    return f"<h1>{posts[1]['title']}</h1>"

@app.get("/api/posts")
def get_posts():
    return posts