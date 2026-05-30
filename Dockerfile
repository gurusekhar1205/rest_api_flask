FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install flask flask_sqlalchemy pymysql pyjwt bcrypt flasgger flask-limiter cryptography

CMD ["python", "app.py"]