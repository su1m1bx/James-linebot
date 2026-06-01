IMAGE_NAME=twitter-bot
CONTAINER_NAME=twitter-bot
PYTHON ?= python3
VENV=.venv
VENV_PYTHON=$(VENV)/bin/python
VENV_PIP=$(VENV)/bin/pip
VENV_STAMP=$(VENV)/.requirements-installed

.PHONY: help
help:
	@echo "make venv         - .venv 가상환경 생성"
	@echo "make install      - 의존성 설치"
	@echo "make freeze       - requirements.txt 갱신"
	@echo "make run          - 로컬 실행"
	@echo "make test         - 문법 검사"
	@echo "make build        - Docker 이미지 빌드"
	@echo "make docker-run   - Docker 실행"
	@echo "make logs         - Docker 로그"
	@echo "make stop         - Docker 중지"
	@echo "make clean        - 캐시 삭제"

.PHONY: venv
venv: $(VENV_PYTHON)

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV)

$(VENV_STAMP): requirements.txt $(VENV_PYTHON)
	$(VENV_PIP) install -r requirements.txt
	@touch $(VENV_STAMP)

.PHONY: install
install: venv $(VENV_STAMP)

.PHONY: freeze
freeze: $(VENV_PYTHON)
	$(VENV_PIP) freeze > requirements.txt

.PHONY: run
run: install
	$(VENV_PYTHON) src/main.py

.PHONY: test
test: $(VENV_PYTHON)
	$(VENV_PYTHON) -m py_compile src/main.py

.PHONY: build
build:
	docker build \
		-f docker/Dockerfile \
		-t $(IMAGE_NAME) \
		.

.PHONY: docker-run
docker-run:
	docker run -d \
		--name $(CONTAINER_NAME) \
		--env-file .env \
		$(IMAGE_NAME)

.PHONY: logs
logs:
	docker logs -f $(CONTAINER_NAME)

.PHONY: stop
stop:
	-docker stop $(CONTAINER_NAME)
	-docker rm $(CONTAINER_NAME)

.PHONY: clean
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
