from flask import Flask
from app.config import Config
from app.extensions import db, migrate, jwt

def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # 注册接口蓝图
    from app.api.auth import auth_bp
    from app.api.user import user_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(user_bp, url_prefix='/api/user')

    return app