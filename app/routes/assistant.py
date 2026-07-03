from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.services.assistant_service import ask_ai

assistant = Blueprint(
    "assistant",
    __name__,
    url_prefix="/assistant"
)


@assistant.route("/", methods=["GET", "POST"])
@login_required
def home():

    answer = None
    question = ""

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        if question:
            answer = ask_ai(question)

    return render_template(
        "assistant/chat.html",
        question=question,
        answer=answer
    )