include Makefile
.PHONY: pqf-source-list
pqf-source-list:
	@$(foreach s,$(SRCFILES_ZC-DM-1280-512),echo '$(s)';)
