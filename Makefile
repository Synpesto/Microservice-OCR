.PHONY: build up down rebuild restart logs clean

build:
	docker compose build --no-cache

up:
	docker compose up -d

down:
	docker compose down

rebuild:
	docker compose down
	docker compose build --no-cache
	docker compose up -d

restart:
	docker compose restart

logs:
	docker compose logs -f

clean:
	docker compose down -v --rmi all
	docker system prune -af
