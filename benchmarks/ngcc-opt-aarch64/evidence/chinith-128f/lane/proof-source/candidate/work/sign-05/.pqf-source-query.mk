include Makefile
.PHONY: pqf-source-list
pqf-source-list:
	@$(foreach s,$(SRCFILES_sm4th_em_d2_128f_loose),echo '$(s)';)
