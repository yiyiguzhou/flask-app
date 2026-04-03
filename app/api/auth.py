from flask import Blueprint, request
from app.extensions import db
from app.models.user import User
from app.utils.response import success, error
from flask_jwt_extended import create_access_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return error('参数缺失')

    if User.query.filter_by(username=username).first():
        return error('用户名已存在')

    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    return success(msg='注册成功')

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return error('账号或密码错误')

    token = create_access_token(identity=user.id)
    return success(data={'token': token}, msg='登录成功')