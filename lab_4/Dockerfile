FROM python:3.9-slim
WORKDIR /code
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
RUN pip install flask redis
COPY . .
CMD ["flask", "run"]