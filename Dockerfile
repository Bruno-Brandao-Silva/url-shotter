FROM python:3.13.7-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN apt-get update && apt-get install -y git curl

ADD . /app

WORKDIR /app

RUN uv sync
# RUN uv run -m compileall -q -f -x 'aenum/_py2.py' .
RUN uv run -m compileall -q -f .

EXPOSE 3000

ENTRYPOINT ["/bin/bash", "-c", "exec -a url-shortter uv run -m src.main"]