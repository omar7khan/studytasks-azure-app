from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory task list (resets when the app restarts - fine for this lab)
tasks = [
    {"title": "Finish cloud computing lab", "done": False},
    {"title": "Push code to GitHub", "done": True},
]


@app.route("/")
def home():
    pending = sum(1 for t in tasks if not t["done"])
    return render_template("index.html", total=len(tasks), pending=pending)


@app.route("/tasks", methods=["GET", "POST"])
def task_list():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            tasks.append({"title": title, "done": False})
        return redirect(url_for("task_list"))
    return render_template("tasks.html", tasks=tasks)


@app.route("/tasks/<int:index>/toggle", methods=["POST"])
def toggle_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
    return redirect(url_for("task_list"))


@app.route("/tasks/<int:index>/delete", methods=["POST"])
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for("task_list"))


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
