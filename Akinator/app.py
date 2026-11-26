from flask import Flask, render_template, request, jsonify
from akipy import Akinator
import uuid

app = Flask(__name__)

# In-memory session store
games = {}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/start', methods=['POST'])
def start_game():
    req = request.get_json(silent=True) or {}

    category = req.get('category', 'Characters').lower()

    # Map categories to real Akinator themes
    theme = 'c'

    if category == 'objects':
        theme = 'o'
    elif category == 'animals':
        theme = 'a'

    aki = Akinator()

    try:
        aki.start_game(
            language='en',
            game_mode=theme,
            child_mode=False
        )

        session_id = str(uuid.uuid4())
        games[session_id] = aki

        return jsonify({
            "session_id": session_id,
            "question": aki.question
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({"error": str(e)}), 400


@app.route('/ask', methods=['POST'])
def ask():
    req = request.get_json(silent=True) or {}

    session_id = req.get('session_id')

    if session_id not in games:
        return jsonify({"error": "Invalid or expired session"}), 400

    # Map frontend answer indexes to Akinator answers
    try:
        raw_ans = req.get('answer')
        ans_idx = int(raw_ans)

        ans_map = {
            0: "yes",
            1: "no",
            2: "idk",
            3: "probably",
            4: "probably not"
        }

        if ans_idx not in ans_map:
            return jsonify({"error": "Invalid answer"}), 400

        answer = ans_map[ans_idx]

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid answer format"}), 400

    aki = games[session_id]

    try:
        aki.answer(answer)

        # Check whether Akinator has made a guess
        if aki.win:
            return jsonify({
                "guess": {
                    "name": aki.name_proposition,
                    "description": aki.description_proposition,
                    "image": aki.photo
                }
            })

        if aki.finished:
            return jsonify({
                "finished": True,
                "message": "The game has ended."
            })

        return jsonify({
            "question": aki.question
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({"error": str(e)}), 400


@app.route('/debug')
def debug():
    import inspect
    from akipy import Akinator

    return f"<pre>{inspect.getsource(Akinator.answer)}</pre>"


if __name__ == '__main__':
    app.run(debug=True)