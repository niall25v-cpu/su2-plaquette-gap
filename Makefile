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
