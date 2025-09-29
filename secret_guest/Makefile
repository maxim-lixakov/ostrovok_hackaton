#!make

include .env.local

VERSION = develop
PIP = .venv/bin/pip
POETRY = .venv/bin/poetry

# Fix docker build on M1/M2
DOCKER_DEFAULT_PLATFORM = linux/amd64

POETRY_INSTALL_FLAGS = --with dev,test

HELP_FUN = \
	%help; while(<>){push@{$$help{$$2//'options'}},[$$1,$$3] \
	if/^([\w-_]+)\s*:.*\#\#(?:@(\w+))?\s(.*)$$/}; \
    print"$$_:\n", map"  $$_->[0]".(" "x(20-length($$_->[0])))."$$_->[1]\n",\
    @{$$help{$$_}},"\n" for keys %help; \

all: help

help: ##@Help Show this help
	@echo -e "Usage: make [target] ...\n"
	@perl -e '$(HELP_FUN)' $(MAKEFILE_LIST)



venv: venv-cleanup  venv-install##@Env Init venv and install poetry dependencies

venv-cleanup: ##@Env Cleanup venv
	@rm -rf .venv || true
	python3.12 -m venv .venv  # TODO: rm
	${PIP} install -U setuptools wheel pip
	${PIP} install -U poetry poetry-bumpversion

venv-install: ##@Env Install requirements to venv
	${POETRY} config virtualenvs.create false
	${POETRY} install --no-root --all-extras ${POETRY_INSTALL_FLAGS} $(ARGS)


db: db-start db-upgrade ##@DB Prepare database (in docker)

db-start: ##@DB Start database
	docker compose up -d --wait db $(DOCKER_COMPOSE_ARGS)

db-revision: ##@DB Generate migration file
	${POETRY} run python3.12 -m secret_guest.db.migrations revision --autogenerate $(ARGS)

db-upgrade: ##@DB Run migrations to head
	${POETRY} run python3.12 -m secret_guest.db.migrations upgrade head $(ARGS)

db-downgrade: ##@DB Downgrade head migration
	${POETRY} run python3.12 -m secret_guest.db.migrations downgrade head-1 $(ARGS)

db-seed: db ##@DB Make seed data
	${POETRY} run python3.12 -m secret_guest.db.scripts.seed_data --demo


poetry-install: ##@Development Install package with dev,test dependencies
	${POETRY} install ${POETRY_INSTALL_FLAGS}

test: db poetry-install ##@Test           Run tests
	${POETRY} run pytest $(PYTEST_ARGS)

dev-server: db-start ##@Application Run development server (without docker)
	${POETRY} run python3.12 -m secret_guest.server $(ARGS)

prod: ##@Application Run production containers (with docker)
	docker compose up --build -d $(ARGS)

prod-cleanup: ##@Application Stop production containers
	docker compose down --remove-orphans $(ARGS)
