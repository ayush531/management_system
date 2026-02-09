from flask import Flask, render_template, request
from ai_pipeline import run_ai_pipeline
from ai_charts import ai_generate_chart

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        question = request.form["question"]
        df = run_ai_pipeline(question)
        data = df.to_html(index=False)
    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
