from flask import Flask, render_template, request, redirect
from flask_login import LoginManager, login_required, current_user
from db_setup import db  
import controllers
from auth.routes import auth_bp
from api import api_bp
from models import User


config = {
    'development': {
        'SQLALCHEMY_DATABASE_URI': 'mysql+pymysql://root:memo123.@localhost/juegos',
        'SQLALCHEMY_TRACK_MODIFICATIONS': False,
        'SECRET_KEY': 'clave_super_segura_12345'
    },
    'testing': {
       
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'SQLALCHEMY_TRACK_MODIFICATIONS': False,
        'SECRET_KEY': 'testing_secret_key'
    }
}

def create_app(config_name):
   
    app = Flask(__name__)

    
    app.config.update(config.get(config_name, {}))

   
    db.init_app(app)
    
    
    login_manager = LoginManager(app)
    login_manager.login_view = 'auth.login'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(api_bp)

   
    @app.route("/")
    @app.route("/juegos")
    @login_required
    def juegos():
        juegos_data = controllers.obtener_juegos()
        return render_template("juegos.html", juegos=juegos_data, usuario=current_user)

    
    return app


if __name__ == "__main__":
    app_dev = create_app('development')
    with app_dev.app_context():
       
        db.create_all()
    app_dev.run(port=8000, debug=True)