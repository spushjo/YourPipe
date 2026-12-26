# The single entry point. Each CI job runs exactly one of these targets.
SHELL := /bin/bash
.DEFAULT_GOAL := help
include tools/kit/kit.mk

.PHONY: help verify

help: ## List the targets
	@grep -hE '^[a-z0-9-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "} {printf "  %-16s %s\n", $$1, $$2}'

# The first features add their own checks to this line (gen-check, lint, typecheck, test, build, e2e).
# The kit's five stay, and the record of a pass is made last: without both, check.py stamp fails.
verify: protected-check kit-check spec-check backlog-check slice-check ## The gate before every push meant for review
	@$(PYTHON) tools/kit/check.py stamp
