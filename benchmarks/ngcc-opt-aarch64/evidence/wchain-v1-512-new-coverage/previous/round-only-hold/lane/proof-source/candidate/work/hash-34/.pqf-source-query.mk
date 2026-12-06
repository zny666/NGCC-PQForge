include Makefile
.PHONY: pqf-source-list
pqf-source-list:
	@$(foreach s,$(SRCFILES_WChain-V1-512),echo '$(s)';)
