FROM python:3.11-slim@sha256:158caf0e080e2cd74a287c3819f1cb52e8af7dd61c61d2b0f1b4aada9ef3fc92

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
# REMOVED: COPY solution_hint.py - this line is deleted