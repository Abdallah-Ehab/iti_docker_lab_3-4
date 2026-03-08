FROM python:3.9-slim

WORKDIR /app

# Install flask
RUN pip install flask

COPY app.py .

# The command to keep the container running
CMD ["python", "app.py"]