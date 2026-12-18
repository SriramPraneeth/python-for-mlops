install:
	python3 -m venv .venv
	.venv/bin/python -m pip install -r requirements.txt
	.venv/bin/python -m pip install ruff
run:
	.venv/bin/python -m data_pipeline.main
clean:
	rm -rf __pycache__ data_pipeline/__pycache__
lint:
	.venv/bin/ruff check data_pipeline/