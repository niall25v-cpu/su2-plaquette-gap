PYTHON ?= python3
.PHONY: basic verify paper lean audit figure
basic:
	$(PYTHON) checks/certificate.py
	$(PYTHON) checks/blocks.py

verify: basic
	$(PYTHON) checks/identities.py
	$(PYTHON) checks/chirality.py
	$(PYTHON) checks/real_bounds.py

figure:
	$(PYTHON) checks/figure.py

paper:
	mkdir -p build
	cd preprints/001 && pdflatex -halt-on-error -interaction=nonstopmode -output-directory=../../build main.tex
	cd preprints/001 && pdflatex -halt-on-error -interaction=nonstopmode -output-directory=../../build main.tex

lean:
	cd lean && lean --version && lean -o Coefficients.olean Coefficients.lean

audit: lean
	cd lean && LEAN_PATH=. lean Audit.lean

.PHONY: verify-resampling resampling-papers paper-002 paper-003 paper-004

verify-resampling:
	@$(PYTHON) -c 'import sys, numpy; sys.exit(0 if __debug__ else "The checks require assertions. Disable Python optimisation.")'
	@set -e; export OPENBLAS_NUM_THREADS=1; \
	for script in checks/002/check_*.py checks/003/check_*.py checks/004/check_*.py; do \
		echo "$$script"; $(PYTHON) "$$script"; \
	done

resampling-papers: paper-002 paper-003 paper-004

paper-002 paper-003 paper-004:
	mkdir -p build/$(@:paper-%=%)
	cd preprints/$(@:paper-%=%) && pdflatex -halt-on-error -interaction=nonstopmode -output-directory=../../build/$(@:paper-%=%) main.tex
	cd preprints/$(@:paper-%=%) && pdflatex -halt-on-error -interaction=nonstopmode -output-directory=../../build/$(@:paper-%=%) main.tex
