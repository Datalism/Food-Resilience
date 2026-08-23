.PHONY: install seed run test reset
install:
	python -m pip install -r requirements.txt
seed:
	python -m app.seed
run:
	uvicorn app.main:app --reload
test:
	pytest -q
reset:
	rm -f food_resilience.db test_food_resilience.db
