.PHONY: run test seed
run:
	flask --app app run --debug
test:
	pytest -q
seed:
	python scripts/seed.py
