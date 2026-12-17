include Makefile.inc

all:
	@$(MAKE) -C src/

gen:
	codespell book/book.md
	@echo '     GEN   README.md TOC' ; ./src/generate-toc < book/book.md > README.md
	@echo '     GEN   README.md content' ; ./src/generate-readme < book/book.md >> README.md
	@./book/gen-html

install:
	@$(MAKE) -C bin $@

uninstall:
	$(RM) -f $(DESTDIR)$(bindir)/desktop-util-*
	$(RM) -f $(DESTDIR)$(bindir)/desktop-pipemenu-*
	$(RM) -f $(DESTDIR)$(bindir)/desktop-two-*

clean:
	@$(MAKE) -C src $@
