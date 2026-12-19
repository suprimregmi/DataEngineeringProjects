from fastapi import FastAPI, Request
#from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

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

templates = Jinja2Templates(directory="templates")

@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts})

@app.get("/api/posts")
def get_posts():
    return posts