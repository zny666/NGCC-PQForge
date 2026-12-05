include Makefile
.PHONY: pqf-source-list
pqf-source-list:
	@$(foreach s,$(SRCFILES_BiT-256),echo '$(s)';)
