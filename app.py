from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    html = """
    <h1>Todo App</h1>

    <form method='POST' action='/add'>
        <input type='text' name='task'>
        <button type='submit'>Add Task</button>
    </form>

    <ul>
    """

    for i, task in enumerate(tasks):
        html += f"""
        <li>
            {task}
            <a href='/delete/{i}'>Delete</a>
        </li>
        """

    html += "</ul>"

    return html

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    tasks.append(task)
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect('/')

app.run(host='0.0.0.0', port=5000)