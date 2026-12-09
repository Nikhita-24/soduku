
from flask import Flask, render_template, request, jsonify, session
from soduku import create_game

app = Flask(__name__)
app.secret_key = "sudokux-secret-key"


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Start a new game
@app.route("/game", methods=["POST"])
def start_game():

    difficulty = request.form.get("difficulty")
    mode = request.form.get("mode", "standard")

    if difficulty not in ["easy", "medium", "hard"]:
        return "Invalid difficulty", 400

    if mode not in ["standard", "x"]:
        return "Invalid game mode", 400

    # Generate Sudoku
    result = create_game(difficulty)

    if result is None:
        return "Puzzle generation failed", 500

    puzzle, solution, player_board = result

    # Store original puzzle and solution on server
    session["puzzle"] = puzzle
    session["solution"] = solution
    session["mode"] = mode

    return render_template(
        "game.html",
        puzzle=player_board,
        difficulty=difficulty.capitalize(),
        mode=mode
    )


# Check player's answers
@app.route("/check", methods=["POST"])
def check_answers():

    solution = session.get("solution")
    puzzle = session.get("puzzle")

    if solution is None or puzzle is None:
        return jsonify({"error": "Game session expired"}), 400

    data = request.get_json(silent=True) or {}
    player_board = data.get("board")

    if (
        not isinstance(player_board, list)
        or len(player_board) != 9
        or any(not isinstance(row, list) or len(row) != 9
               for row in player_board)
    ):
        return jsonify({"error": "Invalid board"}), 400

    wrong = []
    empty = []

    for i in range(9):
        for j in range(9):

            value = player_board[i][j]

            # Prevent changing original puzzle numbers
            if puzzle[i][j] != 0 and value != puzzle[i][j]:
                wrong.append([i, j])
                continue

            if value in (0, None, ""):
                empty.append([i, j])

            elif type(value) is not int or value != solution[i][j]:
                wrong.append([i, j])

    completed = len(wrong) == 0 and len(empty) == 0

    return jsonify({
        "wrong": wrong,
        "empty": empty,
        "completed": completed
    })


if __name__ == "__main__":
    app.run(debug=True)
