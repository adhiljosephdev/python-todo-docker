from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

tasks = []


html = """
<!DOCTYPE html>
<html>

<head>
<title>Todo App</title>
</head>

<body>

<h1>Python Todo App</h1>


<form method="post">
<input name="task" placeholder="Enter task">
<button>Add</button>
</form>


<ul>

{% for task in tasks %}

<li>
{{task}}

<a href="/delete/{{loop.index}}">
Delete
</a>

</li>

{% endfor %}

</ul>


</body>

</html>
"""


@app.route("/", methods=["GET","POST"])
def home():

    if request.method=="POST":

        task=request.form["task"]

        tasks.append(task)

        return redirect("/")


    return render_template_string(html,tasks=tasks)



@app.route("/delete/<int:id>")
def delete(id):

    tasks.pop(id-1)

    return redirect("/")



if __name__=="__main__":

    app.run(host="0.0.0.0",port=5000)