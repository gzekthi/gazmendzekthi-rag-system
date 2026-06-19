.PHONY: install ingest api query test docker-up docker-down clean

install:
	pip install -r requirements.txt

ingest:
	python scripts/ingest.py

api:
	uvicorn app.main:app --reload

query:
	python scripts/query.py

test:
	pytest -q

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down

clean:
	rm -rf chroma_db .pytest_cache __pycache__ app/__pycache__ app/services/__pycache__
