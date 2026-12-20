include ../Makefile.inc

SCRIPTS = \
	desktop-pipemenu-places.py \
	desktop-pipemenu-keybinds.py \
	desktop-util-menu.sh

all:
	@echo no-op

install: $(SCRIPTS)
	install -m 755 -d $(DESTDIR)$(bindir)
	install -m 755 $^ $(DESTDIR)$(bindir)
