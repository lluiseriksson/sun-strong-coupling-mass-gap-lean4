SHELL := /bin/bash
export PYTHONDONTWRITEBYTECODE := 1
export SOURCE_DATE_EPOCH := 1797120000
export FORCE_SOURCE_DATE := 1

.PHONY: check pdf tests sources
check: tests
	python3 -W error verify/check_package.py
	sha256sum --check SHA256SUMS

tests:
	python3 -W error verify/verify_zero_float.py
	pytest -W error -p no:cacheprovider -q verify/tests

pdf:
	@set -euo pipefail; cd paper; tmp=$$(mktemp -d); trap 'rm -rf -- "$$tmp"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$$tmp" main.tex > "$$tmp/run" || { cat "$$tmp/run"; exit 1; }; \
	done; \
	if grep -Ei 'warning:|overfull|underfull|missing character|^!' "$$tmp/main.log"; then exit 1; fi; \
	pdfinfo "$$tmp/main.pdf" | grep -E '^Author|^Pages|^Page size'; \
	pdftotext -layout "$$tmp/main.pdf" "$$tmp/main.txt"; \
	if grep -En '–|—|\?\?' "$$tmp/main.txt"; then exit 1; fi; \
	cp "$$tmp/main.pdf" "$$tmp/main.log" .

sources:
	bash verify/replay_lean.sh check
	python3 -W error verify/check_package.py --sources
