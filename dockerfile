FROM python:3.9.23-slim-trixie

WORKDIR /app/guess_game

COPY . /app/guess_game

RUN pip install -r /app/guess_game/requirements.txt

CMD ["python", "guess.py"]