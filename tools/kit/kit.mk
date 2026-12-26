# The kit's targets. The root Makefile includes this file; product targets go in the root Makefile.
PYTHON ?= python3
BASE ?= $(shell git rev-parse --verify --quiet origin/main >/dev/null && echo origin/main || echo main)
# Where backend modules live, and the package each opens to the others. Set both in the root Makefile, after the include, if /architect decides otherwise; the environment is ignored, because Windows sets PUBLIC itself.
MODULES = backend/internal/modules
PUBLIC = contract

.PHONY: kit-check spec-check backlog-check slice-check protected-check prompt-tests night models start usage

kit-check: ## The kit itself: settings, skills, agents, prompt-test files, and the tests of its tools and hooks
	$(PYTHON) tools/kit/config_check.py
	$(PYTHON) -m unittest discover -s tools/kit/tests
	node --test tools/kit/tests/hooks.test.mjs

spec-check: ## Spec and ADRs: headers, links, no open decision under a finished text
	$(PYTHON) tools/kit/check.py spec

backlog-check: ## The feature list, and that this branch changed only what it may
	$(PYTHON) tools/kit/check.py backlog --against $(BASE)

slice-check: ## Module boundaries: imports and table ownership
	$(PYTHON) tools/kit/slice_check.py imports --modules $(MODULES) --public $(PUBLIC)
	$(PYTHON) tools/kit/slice_check.py tables --modules $(MODULES)

protected-check: ## Files this branch may not change, and strays in the root (tools/kit/protected.json)
	$(PYTHON) tools/kit/check.py protected --against $(BASE)

models: ## Apply .claude/models.toml (who works with which model) and show the result
	$(PYTHON) tools/kit/models.py apply

start: ## Open a stage with its model for the whole session: make start RUN="spec 02-readings"
	@$(PYTHON) tools/kit/models.py start "$(RUN)"

DAYS ?= 30
usage: ## What the night runs cost, by model and kind of work (DAYS=30)
	@$(PYTHON) tools/kit/models.py usage --days $(DAYS)

RUNS ?= 3
ARMS ?= none
prompt-tests: ## The reviewers against six cases with known answers (uses your plan; RUNS=1 is cheaper, ARMS=with-without doubles it)
	claude plugin eval .claude --no-publish --allow-tools 'Bash(python3:*)' --runs $(RUNS) --ablation $(ARMS)

night: ## What an unattended run would do now; start one with python3 tools/kit/night_run.py
	$(PYTHON) tools/kit/night_run.py --dry-run
