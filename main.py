from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from mentor import ask_ai, generate_quiz, load_memory, save_memory

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    memory = load_memory()
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "memory": memory}
    )


@app.post("/ask", response_class=HTMLResponse)
async def ask(request: Request, question: str = Form(...)):
    answer = ask_ai(question)
    memory = load_memory()

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "memory": memory, "answer": answer}
    )


@app.post("/quiz", response_class=HTMLResponse)
async def quiz(request: Request, topic: str = Form(...)):
    memory = load_memory()

    memory["practice_topics"].append(topic)
    memory["study_sessions"] += 1
    save_memory(memory)

    quiz_output = generate_quiz(topic)

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "memory": memory, "quiz": quiz_output}
    )