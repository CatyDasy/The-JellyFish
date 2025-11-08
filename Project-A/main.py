print("Loading...")
from todos import load_todos
from flask import Flask, render_template
import datetimes as dts
import datetimeInfo as dtinfo

app = Flask(__name__)
import json
from datetime import datetime


def grep_todos(name):
        
    with open(f"static/json/todos-{name}.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    day = dts.Day("Asia/Jakarta")

    time_string = dtinfo.DetailedDatetime("Asia/Jakarta", format_="%I:%M %p")
    requested = datetime.strptime(time_string, "%I:%M %p").time()

    # Convert schedule keys to time objects
    schedule = []
    for t_str in data["TODOS"][day]:
        t = datetime.strptime(t_str, "%I:%M %p").time()
        schedule.append((t, t_str))

    # sort by time
    schedule.sort(key=lambda x: x[0])

    # find the latest time <= requested
    last_key = None
    for t, t_str in schedule:
        if t <= requested:
            last_key = t_str
        else:
            break

    # if no earlier slot exists, return None (or choose behavior)
    if last_key is None:
        return None
    
    return data["TODOS"][day][last_key]

@app.route("/")
def home():
    return render_template(
        "index.html",
        date=dts.Day("Asia/Jakarta"),
        todos=load_todos("samil"),
    )


@app.route("/musa")
def musa():
    tdosa = grep_todos("musa")
    return render_template(
        "musa.html",
        day=dts.Day("Asia/Jakarta"),
        date=dtinfo.DetailedDatetime("Asia/Jakarta", format_="%I:%M %p"),
        todos=tdosa,
    )


@app.route("/samil")
def samil():
    tdosa = grep_todos("samil")
    return render_template(
        "samil.html",
        day=dts.Day("Asia/Jakarta"),
        date=dtinfo.DetailedDatetime("Asia/Jakarta", format_="%I:%M"),
        todos=tdosa,
    )


@app.route("/yusa")
def yusa():
    tdosa = grep_todos("yusa")
    return render_template(
        "yusa.html",
        day=dts.Day("Asia/Jakarta"),
        date=dtinfo.DetailedDatetime("Asia/Jakarta", format_="%I:%M"),
        todos=tdosa,
    )


if __name__ == "__main__":
    app.run(debug=True)