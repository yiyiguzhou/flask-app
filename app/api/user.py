from flask import Blueprint
from app.utils.response import success
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.user import User

user_bp = Blueprint('user', __name__)

@user_bp.route('/info', methods=['GET'])
@jwt_required()
def info():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return success(data={
        'id': user.id,
        'username': user.username,
        'create_time': user.create_time.strftime('%Y-%m-%d %H:%M:%S')
    })