.PHONY: build up down rebuild restart logs clean

build:
	docker compose build --no-cache

up:
	docker compose up -d

down:
	docker compose down

rebuild:
	docker compose build
	docker compose up -d

restart:
	docker compose restart

logs:
	docker compose logs -f

clean:
	docker compose down -v --rmi all
	docker system prune -af

clean-image:
	docker image prune -v
