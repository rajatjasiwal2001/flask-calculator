from flask import Flask, render_template, request, redirect
import pymysql


app = Flask(__name__)

import pymysql

def connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="calculator_db"
    )


@app.route("/")
def home():
    return render_template("add_calculation.html")

@app.route("/add_calc", methods=["POST"])
def add_calc():
    conn = connection()
    num1 = float(request.form["num1"])
    num2 = float(request.form["num2"])
    operation = request.form["operation"]

    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2 if num2 != 0 else 0
    else:
        result = 0

    with conn.cursor() as cur:
        cur.execute("INSERT INTO calculations (num1, num2, operation, result) VALUES (%s, %s, %s, %s)",
                    (num1, num2, operation, result))
        conn.commit()
    return redirect("/calculations")

@app.route("/calculations")
def calculations():
    conn = connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM calculations")
        data = cur.fetchall()
    return render_template("calculations.html", data=data)

@app.route("/delete/<int:id>")
def delete(id):
    conn = connection()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM calculations WHERE id=%s", (id,))
        conn.commit()
    return redirect("/calculations")

@app.route("/update_calc/<int:id>")
def update_calc(id):
    conn = connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM calculations WHERE id=%s", (id,))
        data = cur.fetchone()
    return render_template("update_calc.html", data=data)

@app.route("/update_data", methods=["POST"])
def update_data():
    conn = connection()
    id = request.form["id"]
    num1 = float(request.form["num1"])
    num2 = float(request.form["num2"])
    operation = request.form["operation"]

    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2 if num2 != 0 else 0
    else:
        result = 0

    with conn.cursor() as cur:
        cur.execute("UPDATE calculations SET num1=%s, num2=%s, operation=%s, result=%s WHERE id=%s",
                    (num1, num2, operation, result, id))
        conn.commit()
    return redirect("/calculations")

if __name__ == "__main__":
    app.run(debug=True)
