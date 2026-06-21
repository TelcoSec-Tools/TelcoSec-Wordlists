.PHONY: format check build-all

format:
	python3 scripts/format_wordlists.py

check:
	# A simple check to ensure wordlists are formatted
	python3 scripts/format_wordlists.py
	@if [ -n "$$(git status --porcelain | grep '.txt$$')" ]; then \
		echo "Formatting errors found. Please run 'make format' and commit the changes."; \
		exit 1; \
	fi
	@echo "All wordlists are formatted correctly."

build-all:
	@echo "Building master wordlist..."
	@echo "# TelcoSec Academy - https://app.telcosec.net/" > telcosec-master-wordlist.txt
	@echo "" >> telcosec-master-wordlist.txt
	@find apns credentials plmns protocols -name "*.txt" -exec cat {} + | grep -v "^#" | grep -v "^$$" | sort | uniq >> telcosec-master-wordlist.txt
	@echo "Created telcosec-master-wordlist.txt"
