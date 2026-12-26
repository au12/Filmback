# The films of every Filmback.
#
#     make test       is every recipe in order, and do the colors in films/look belong to it?
#     make look       develops the 192 colors anew, with the engines of the repositories in CAMERAS
#
# Needs python3 with numpy and pillow. GPL-2.0-or-later.

PY      := python3
CAMERAS := $(wildcard ../filmback-5dc ../filmback-eosr)

.PHONY: test look
test:
	$(PY) tools/check.py $(CAMERAS)
look:
	$(PY) tools/look.py $(CAMERAS)
