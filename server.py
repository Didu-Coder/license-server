from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

def load_licenses():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "data", "licenses.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("machines", {})   # ← "machines"の中を取得

@app.route("/verify", methods=["POST"])
def verify():
    try:
        data = request.get_json()
        mid = data.get("mid", "").strip()

        machines = load_licenses()

        if mid in machines:
            user = machines[mid]
            if user.get("active", False):
                return jsonify({
                    "status": "ok",
                    "name": user.get("name", ""),
                })
            else:
                return jsonify({
                    "status": "banned",
                    "msg": "授权已禁用"
                })
        else:
            return jsonify({
                "status": "fail",
                "msg": "未授权设备"
            })
    except Exception as e:
        return jsonify({
            "status": "error",
            "msg": str(e)
        }), 500

@app.route("/", methods=["GET"])
def home():
    return "License Server Running ✅"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)