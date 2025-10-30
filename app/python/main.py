from pydantic_ai.agent import Agent
from pydantic_ai.models.google import GoogleModel  # ✅ use the latest class
from pydantic import BaseModel
from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

# use the correct Gemini model ID
# model = GoogleModel("gemini-2.0-flash")
model = GoogleModel("gemini-2.0-flash-lite")

class Book(BaseModel):
    # title: str
    # author:str
    # printedyear: int
    greeting: str
    language: str

agent = Agent(
    model,
    # instructions="You are a friendly AI assistant."
    # instructions="Extract the book's title, author, printed year,published year from the text.",
    instructions="Give responses to user",
    # output_type=Book
)

app = FastAPI()
templates = Jinja2Templates(directory="../templates")

@app.get("/", response_class=HTMLResponse)
async def get_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    result = agent.run_sync(req.message)
    print(result)
    print(dir(result))
    return {"reply": result.output}



# Only run this when executing the file directly
if __name__ == "__main__":
    text = "My name is Vishnu.Add 10 and 32."
    result = agent.run_sync(text)
    print(result.output)