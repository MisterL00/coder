.PHONY: run install clean venv

run:
	../.venv/bin/python main.py

install:
	pip install -r requirements.txt

clean:
	rm -rf __pycache__ *.pyc
