PYTHON ?= python3
.PHONY: basic verify paper lean audit replay figure
basic:
	$(PYTHON) checks/certificate.py
	$(PYTHON) checks/blocks.py

verify: basic
	$(PYTHON) checks/identities.py
	$(PYTHON) checks/chirality.py
	$(PYTHON) checks/real_bounds.py
	$(PYTHON) checks/interference.py

figure:
	$(PYTHON) checks/figure.py

paper:
	mkdir -p build
	cd preprints/001 && pdflatex -halt-on-error -interaction=nonstopmode -output-directory=../../build main.tex
	cd preprints/001 && pdflatex -halt-on-error -interaction=nonstopmode -output-directory=../../build main.tex

lean:
	cd lean && lean --version && lean -DwarningAsError=true -o Coefficients.olean Coefficients.lean
	cd lean && lean -DwarningAsError=true -o Interference.olean Interference.lean

audit: lean
	$(PYTHON) checks/lean_audit.py

replay: audit
	cd lean && LEAN_PATH=. leanchecker --fresh -v Coefficients
	cd lean && LEAN_PATH=. leanchecker --fresh -v Interference
