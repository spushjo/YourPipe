# The single entry point. Each CI job runs exactly one of these targets.
SHELL := /bin/bash
.DEFAULT_GOAL := help
include tools/kit/kit.mk

# npm writes this file last, so it is older than the lock file exactly when packages are missing.
PACKAGES := frontend/node_modules/.package-lock.json
ACTIONLINT := go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.12

.PHONY: help verify deps lint format commit-check title-check reference reference-check

help: ## List the targets
	@grep -hE '^[a-z0-9-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "} {printf "  %-16s %s\n", $$1, $$2}'

deps: ## Install the frontend packages, and with them the commit hooks
	cd frontend && npm ci

$(PACKAGES): frontend/package-lock.json
	cd frontend && npm ci

lint: $(PACKAGES) ## ESLint, shellcheck over scripts and commit hooks, actionlint over the workflows
	cd frontend && npm run lint
	shellcheck --severity=style $(shell git ls-files '*.sh' 'frontend/.husky/*')
	$(ACTIONLINT)

format: $(PACKAGES) ## Rewrite what the linters can repair
	cd frontend && npm run format

commit-check: $(PACKAGES) ## The commit hooks refuse, repair and let through what they should
	node --test tests/hooks/commits.test.mjs

title-check: $(PACKAGES) ## The pull request's title is a good commit title (asks GitHub, so not part of verify; PR=12, else this branch's)
	@title="$$(gh pr view $(PR) --json title --jq .title)" && printf '%s' "$$title" | frontend/node_modules/.bin/commitlint --config frontend/pull-request-title.config.js

reference: ## Compute the expected numbers from the customer's files and write them into the spec
	$(PYTHON) tools/reference/build.py

reference-check: ## The expected numbers and the spec's generated blocks are current
	$(PYTHON) tools/reference/build.py --check

# The first features add their own checks to this line (gen-check, lint, typecheck, test, build, e2e).
# The kit's five stay, and the record of a pass is made last: without both, check.py stamp fails.
verify: protected-check kit-check spec-check backlog-check slice-check reference-check lint commit-check ## The gate before every push meant for review
	@$(PYTHON) tools/kit/check.py stamp
