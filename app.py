from flask import Flask, render_template
from flask_socketio import SocketIO
 
app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*",async_mode="threading")
 
@app.route("/")
def index():
    return render_template("index.html")
 
@socketio.on("offer")
def handle_offer(data):
    socketio.emit("offer", data, broadcast=True, include_self=False)
 
@socketio.on("answer")
def handle_answer(data):
    socketio.emit("answer", data, broadcast=True, include_self=False)
 
@socketio.on("candidate")
def handle_candidate(data):
    socketio.emit("candidate", data, broadcast=True, include_self=False)
 
@socketio.on("message")
def handle_message(msg):
    socketio.emit("message", msg, broadcast=True)
 
if __name__ == "__main__":
    print("Server Started")
    socketio.run(app, host="0.0.0.0", port=5000,debug=True)

