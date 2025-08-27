.PHONY: lint fmt test check-all migrate upgrade run run-docker down migrate-docker test-docker

lint:
	ruff check . --fix

fmt:
	black .

test:
	pytest -v

check-all: lint fmt test

migrate:
	alembic revision --autogenerate -m "$(msg)"

upgrade:
	alembic upgrade head

run:
	uvicorn src.main:app --reload

run-docker:
	docker compose up --build

down:
	docker compose down

migrate-docker:
	docker compose run --rm api alembic upgrade head

test-docker:
	docker compose run --rm \
		--entrypoint pytest \
		-e TEST_DATABASE_URL=$$(grep TEST_DATABASE_URL .env | cut -d '=' -f2) \
		api tests -v
