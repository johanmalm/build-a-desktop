include ../Makefile.inc

SCRIPTS = \
	desktop-util-menu.sh

all:
	@echo no-op

install: $(SCRIPTS)
	install -m 755 -d $(DESTDIR)$(bindir)
	install -m 755 $^ $(DESTDIR)$(bindir)
