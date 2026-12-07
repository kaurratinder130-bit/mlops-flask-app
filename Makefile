install:
	pip install -r requirements.txt

train:
	python train_model.py

test:
	python -m pytest -v

build:
	docker build -t mlops-flask-app .

run:
	docker run -p 8080:8080 mlops-flask-app
