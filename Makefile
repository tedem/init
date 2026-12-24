# Shortcuts for bin/dotfiles. Add DRY_RUN=1 to preview: make install DRY_RUN=1

CLI   := bin/dotfiles
FLAGS := $(if $(DRY_RUN),--dry-run)

.DEFAULT_GOAL := help
.PHONY: help backup install restore status diff macos lint secrets

help: ## Show the available commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-z]+:.*## / {printf "  \033[36m%-8s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

backup: ## Copy this Mac's configuration and packages into the repo
	@$(CLI) backup $(FLAGS)

install: ## Set up a Mac: Command Line Tools, Homebrew, configs, packages
	@$(CLI) install $(FLAGS)

restore: ## Copy the repo's configuration onto this Mac
	@$(CLI) restore $(FLAGS)

status: ## Show which files match or differ
	@$(CLI) status

diff: ## Show the differences between the repo and this Mac
	@$(CLI) diff

macos: ## Apply macOS preferences (review macos/defaults.sh first)
	@macos/defaults.sh $(FLAGS)

lint: ## Check the shell scripts with shellcheck
	@shellcheck bin/dotfiles macos/defaults.sh

secrets: ## Scan the repo and its history for secrets with gitleaks
	@gitleaks git --redact --verbose .
