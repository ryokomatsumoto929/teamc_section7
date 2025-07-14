from flask import Blueprint, jsonify

bp = Blueprint('api', __name__)  # APIのグループを作る

@bp.route('/ping')  # http://localhost:5000/ping にアクセス
def ping():
    return jsonify({"message": "pong!"})
