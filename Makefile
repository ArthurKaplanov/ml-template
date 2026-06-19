install:
	uv sync

test:
	uv run pytest

lint:
	uv run ruff check src tests

format:
	uv run black src tests

train:
	uv run python -m {{ cookiecutter.package_name }}.models.train_model

predict:
	uv run python -m {{ cookiecutter.package_name }}.models.predict_model

notebook:
	uv run jupyter notebook