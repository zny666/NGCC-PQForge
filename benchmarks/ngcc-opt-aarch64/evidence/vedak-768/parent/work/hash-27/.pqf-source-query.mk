include Makefile
.PHONY: pqf-source-list
pqf-source-list:
	@$(foreach s,$(SRCFILES_Vedak-768),echo '$(s)';)
