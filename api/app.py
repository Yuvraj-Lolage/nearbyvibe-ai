from flask import Flask
from routes.suggest_routes import suggest_bp

def create_app():

    app = Flask(__name__)

    # register routes
    app.register_blueprint(suggest_bp, url_prefix="/api")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)