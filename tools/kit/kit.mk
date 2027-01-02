# The kit's targets. The root Makefile includes this file; product targets go in the root Makefile.
PYTHON ?= python3
# What this branch is compared with: its milestone's branch, or main. CI says it, because a pull request names it.
BASE ?= $(shell $(PYTHON) tools/kit/check.py base 2>/dev/null || echo main)
# Where backend modules live, and the package each opens to the others. Set both in the root Makefile, after the include, if /architect decides otherwise; the environment is ignored, because Windows sets PUBLIC itself.
MODULES = backend/internal/modules
PUBLIC = contract

.PHONY: kit-check kit-tests hook-tests spec-check backlog-check slice-check protected-check github-check prompt-tests night models start usage

kit-check: kit-tests hook-tests ## The kit itself: settings, skills, agents, prompt-test files, and the tests of its tools and hooks
	$(PYTHON) tools/kit/config_check.py

kit-tests:
	$(PYTHON) tools/kit/side_by_side.py

hook-tests:
	node --test tools/kit/tests/hooks.test.mjs

spec-check: ## Spec, ADRs and design: headers, links, maps, no open decision under a finished text
	$(PYTHON) tools/kit/check.py spec

backlog-check: ## The feature list, and that this branch changed only what it may
	$(PYTHON) tools/kit/check.py backlog --against $(BASE)

slice-check: ## Module boundaries: imports and table ownership
	$(PYTHON) tools/kit/slice_check.py imports --modules $(MODULES) --public $(PUBLIC)
	$(PYTHON) tools/kit/slice_check.py tables --modules $(MODULES)

protected-check: ## Files this branch may not change, and strays in the root (tools/kit/protected.json)
	$(PYTHON) tools/kit/check.py protected --against $(BASE)

github-check: ## Whether GitHub protects main and keeps the repository private (asks GitHub, so not part of verify)
	@$(PYTHON) tools/kit/check.py github

models: ## Apply .claude/models.toml (who works with which model) and show the result
	$(PYTHON) tools/kit/models.py apply

start: ## Open a stage with its model for the whole session: make start RUN=spec
	@$(PYTHON) tools/kit/models.py start "$(RUN)"

DAYS ?= 30
usage: ## What sessions and night runs on this machine cost, by stage and model (DAYS=30)
	@$(PYTHON) tools/kit/models.py usage --days $(DAYS)

# Once each by default, twice at most: every run uses the owner's plan.
RUNS ?= 1
ARMS ?= none
CASE ?= *
# The runs get a shell only where Claude Code can confine it. On Windows it can't and refuses to start, so domain-auditor calculates by hand there.
EVAL_SHELL = $(if $(filter Windows_NT,$(OS)),,--allow-tools 'Bash(python3:*)')
prompt-tests: ## The reviewers against seven cases with known answers (uses your plan; RUNS=2 at most, CASE='critic-*' for some, ARMS=with-without doubles it)
	$(if $(filter 1 2,$(RUNS)),,$(error RUNS is 1 or 2))
	"$(shell $(PYTHON) tools/kit/models.py claude)" plugin eval .claude --no-publish $(EVAL_SHELL) --case '$(CASE)' --runs $(RUNS) --ablation $(ARMS) --judge-model sonnet -j 6

night: ## What the night runner would do now; start it with python3 tools/kit/night_run.py
	$(PYTHON) tools/kit/night_run.py --dry-run
