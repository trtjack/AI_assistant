import os
from flask import Flask, render_template, request
from groq import Groq

app = Flask(__name__)

client = Groq(
    api_key="paste api key here"
)


@app.route("/", methods=["GET", "POST"])
def index():
    explanation = ""
    user_input = ""

    if request.method == "POST":
        user_input = request.form.get("text_input", "").strip()

        if user_input:
            try:
                chat_completion = client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful dictionary and encyclopedia assistant that focuses on terms and concepts related to programming. Explain the word or concept the user provides clearly and simply in 1-3 sentences."
                        },
                        {
                            "role": "user",
                            "content": user_input,
                        }
                    ],
                    model="llama-3.1-8b-instant",
                    temperature=0.5,
                )
                explanation = chat_completion.choices[0].message.content
            except Exception as e:
                explanation = f"Error: {str(e)}"

    return render_template("index.html", explanation=explanation, user_input=user_input)


if __name__ == "__main__":
    app.run(debug=True)
