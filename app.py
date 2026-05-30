from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
import jwt
import datetime
import bcrypt
from functools import wraps
import time

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flasgger import Swagger

app = Flask(__name__)

# ---------------- CONFIG ----------------
app.config['SECRET_KEY'] = 'mysecretkey123'
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:root123@db/flask_api_db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

limiter = Limiter(get_remote_address, app=app)
Swagger(app)

# ---------------- MODEL ----------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

# ---------------- WAIT FOR DB ----------------
with app.app_context():
    for i in range(10):
        try:
            db.create_all()
            print("✅ Database connected!")
            break
        except Exception as e:
            print("⏳ Waiting for DB...", e)
            time.sleep(3)

# ---------------- AUTH USERS ----------------
auth_users = [
    {
        "id": 1,
        "email": "admin@gmail.com",
        "password": bcrypt.hashpw("admin123".encode('utf-8'), bcrypt.gensalt()),
        "role": "admin"
    }
]

# ---------------- DECORATORS ----------------
def token_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get('Authorization')

        if not auth_header:
            return jsonify({"error": "Token missing"}), 401

        token = auth_header.split(" ")[1]

        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            request.user = data
        except:
            return jsonify({"error": "Invalid token"}), 401

        return f(*args, **kwargs)
    return wrapper


def role_required(role):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if request.user.get("role") != role:
                return jsonify({"error": "Forbidden"}), 403
            return f(*args, **kwargs)
        return wrapper
    return decorator

# ---------------- ROUTES ----------------

@app.route('/')
def home():
    return jsonify({"message": "REST API is running"})


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    for user in auth_users:
        if user['email'] == data['email'] and bcrypt.checkpw(
            data['password'].encode('utf-8'),
            user['password']
        ):
            access_token = jwt.encode(
                {
                    "user_id": user["id"],
                    "role": user["role"],
                    "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=15)
                },
                app.config['SECRET_KEY'],
                algorithm="HS256"
            )

            refresh_token = jwt.encode(
                {
                    "user_id": user["id"],
                    "exp": datetime.datetime.utcnow() + datetime.timedelta(days=7)
                },
                app.config['SECRET_KEY'],
                algorithm="HS256"
            )

            return jsonify({
                "access_token": access_token,
                "refresh_token": refresh_token
            })

    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/refresh', methods=['POST'])
def refresh():
    token = request.json.get("refresh_token")

    try:
        data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])

        new_token = jwt.encode(
            {
                "user_id": data["user_id"],
                "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=15)
            },
            app.config['SECRET_KEY'],
            algorithm="HS256"
        )

        return jsonify({"access_token": new_token})

    except:
        return jsonify({"error": "Invalid refresh token"}), 401

@app.route('/users', methods=['GET'])
@token_required
def get_users():
    users = User.query.all()
    return jsonify([{"id": u.id, "name": u.name} for u in users])


@app.route('/users', methods=['POST'])
@token_required
@role_required("admin")
def create_user():
    data = request.get_json()
    user = User(name=data["name"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"id": user.id, "name": user.name})


# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)