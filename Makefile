install:
	poetry install
project:
	poetry run python labyrinth_game/main.py
build:
	poetry build
publish:
	poetry publish --dry-run
package-install:
	poetry add ./dist/*.whl
lint:
	poetry run ruff check .
