import os
import time
import json

from flask import Flask, render_template, stream_with_context, Response

app = Flask(__name__, template_folder='templates')

message = "Hello world! Here is your stream message. Enjoy! The quick brown fox jumps over the lazy dog."

@app.route("/stream-message", methods=["GET"])
def stream_message():
    def generate():
        for i, c in enumerate(message):
            data = {
                "index": i,
                "message": c,
                "timestamp": time.time()
            }
            yield json.dumps(data) + "\n"
            time.sleep(.05)

    return Response(
        stream_with_context(generate()),
        mimetype="application/x-ndjson"
    )

@app.route("/", methods=["GET"])
def index():
    return render_template("pages/index.html")

FLASK_HOST = os.environ.get("FLASK_HOST")
FLASK_PORT = os.environ.get("FLASK_PORT")

if __name__ == "__main__":
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=True)