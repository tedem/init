SCRIPT := scripts/dotfiles.sh

.DEFAULT_GOAL := help
.PHONY: help backup restore diff dry-restore lint

help: ## Show available commands
	@grep -E '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

backup: ## Copy configs from this machine into the repo
	@$(SCRIPT) backup

restore: ## Copy configs from the repo onto this machine
	@$(SCRIPT) restore

dry-restore: ## Preview restore without changing anything
	@$(SCRIPT) restore --dry-run

diff: ## Show differences between repo and machine
	@$(SCRIPT) diff

lint: ## Lint shell scripts with shellcheck
	@shellcheck $(SCRIPT) dotfiles/zsh/.zprofile
