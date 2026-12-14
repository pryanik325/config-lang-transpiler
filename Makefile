.PHONY: test run clean install

install:
	pip install -r requirements.txt

test:
	python -m unittest discover -s tests -v

run:
	python -m src.main < examples/example1_server.cfg

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -name "*.pyc" -delete