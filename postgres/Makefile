deploy:
	docker compose --env-file .env up -d

kill:
	docker compose --env-file .env down

test:
	make deploy
	poetry run python -m pytest main.py
