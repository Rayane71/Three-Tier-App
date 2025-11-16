from flask import Flask, jsonify
import psycopg2
import time

app = Flask(__name__)

def get_message():
    # Wait for database to finish starting (first run)
    time.sleep(2)

    conn = psycopg2.connect(
        host="db",
        database="mydb",
        user="admin",
        password="admin"
    )
    cur = conn.cursor()
    cur.execute("SELECT text FROM messages LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row[0]

@app.route("/message")
def message():
    return jsonify({"message": get_message()})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
