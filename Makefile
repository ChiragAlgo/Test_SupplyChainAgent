.PHONY: install run test build

install:
	pip install -r requirements.txt

run:
	python main.py optimize-route --source WH-NYC-01 --dest WH-LA-05

test:
	pytest tests/

build:
	docker build -t supply-chain-agent:latest .
