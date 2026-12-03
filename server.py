# Runs your real Python AI for the Connect 4 UI
# Put this file and connect4_backend.html in the same folder as search.py, load_game.py etc.
#   pip install flask
#   python server.py   then open http://127.0.0.1:5001

from flask import Flask, request, jsonify, send_from_directory

from load_game import load_engine
from search import SearchEngine

Connect4 = load_engine()["Connect4"]
app = Flask(__name__)



@app.get("/")
def index():
    return send_from_directory(".", "connect4_backend.html")


# The page sends board[row][col] (row 0 = top, 0/1/2) and whose turn it is
@app.post("/api/move")
def move():
    data = request.get_json()
    g = Connect4()
    g.board = data["board"]
    g.current = data["player"]
    g.moves_played = sum(cell != 0 for row in g.board for cell in row)
    return jsonify(col=SearchEngine(depth=8, time_limit=1.0).choose_move(g))


if __name__ == "__main__":
    app.run(port=5001)
