import os
from flask import Flask, render_template, request,session,redirect,url_for
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# Set OpenRouter config
os.environ["OPENAI_API_KEY"] = api_key
os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"

# Flask App
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")


@app.route("/", methods=["GET", "POST"])
def index():
    response = ""
    if request.method == "POST":
        user_input = request.form.get("user_input")
        
        # ✅ Chat model initialized here (after env is loaded)
        chat_model = ChatOpenAI(
            
            openai_api_key=api_key,
            openai_api_base="https://openrouter.ai/api/v1"
        )

        try:
            raw_response = chat_model.invoke([HumanMessage(user_input)])
            response = raw_response.content
        except Exception as e:
            response = f"Error: {e}"

    return render_template("index.html", response=response)
    return render_template("index.html")

if __name__=="__main__":  