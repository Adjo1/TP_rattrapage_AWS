venv:
	python3 -m venv venv
	echo "virtual environment created"

install:
	pip3 install -r requirements.txt
	echo "dependencies installed"
run:

