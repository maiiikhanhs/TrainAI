# server.py
from flask import Flask, request, jsonify
import json

app = Flask(__name__)
q_table = {}

try:
    with open('q_table_normalized.json', 'r', encoding='utf-8') as f:
        q_table = json.load(f)
    print("--- Đã tải Q-table. Server sẵn sàng. ---")
except FileNotFoundError:
    print("--- LỖI: Không tìm thấy file 'q_table_normalized.json'. ---")
    exit()

@app.route('/suggest', methods=['POST'])
def suggest_recipe():
    data = request.get_json()

    if not data or 'ingredients' not in data:
        return jsonify({"error": "Dữ liệu không hợp lệ. Cần có key 'ingredients'."}), 400

    ingredients = data['ingredients']
    state_key = str(tuple(sorted(ingredients)))

    print(f"Nhận yêu cầu cho trạng thái: {state_key}")

    actions_for_state = q_table.get(state_key)

    if actions_for_state:
        best_action = max(actions_for_state, key=actions_for_state.get)
        suggestion = best_action
        score = actions_for_state[best_action]
        print(f"Gợi ý: '{suggestion}' với điểm số {score}")
    else:
        suggestion = "Không có gợi ý phù hợp."
        score = 0
        print("Không có kinh nghiệm cho trạng thái này.")

    return jsonify({
        "suggestion": suggestion,
        "score": score
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)