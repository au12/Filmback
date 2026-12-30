# The films of every Filmback.
#
#     make test       is every recipe in order, and do the colors in films/look belong to it?
#     make match      do the rules of docs/new-film.md still give the color films? Needs one camera's repository and cc
#     make look       develops the 192 colors anew, with the engines of the repositories in CAMERAS
#     make site       the Film Lab for all cameras, build/site. Needs `make lab` in each camera's repository.
#                     PINNED=1: the versions in lab/cameras.json, after `lab/cameras.py fetch`
#     make standard   do the cameras' repositories look and work as docs/standard.md says?
#     make zip        what gets published: the films, for a card that has Filmback already
#     make test-lab   does it make the same prints as the cameras, and does the page work?
#     make screens    the Film Lab's pictures in docs/screenshots
#
# Needs python3 with numpy and pillow, and for the Film Lab clang, wasm-ld, node and Playwright. GPL-2.0-or-later.

PY      := python3
CAMERAS := $(wildcard ../filmback-5dc ../filmback-eosr)

.PHONY: test look match site test-lab screens zip standard
# the films by themselves, as they are published
NAME    := Filmback-Films-$(shell cat VERSION)
zip:
	rm -rf build/$(NAME) build/$(NAME).zip && mkdir -p build/$(NAME)/card/FILMBACK/FILMS
	cp films/*.FLM films/ORDER.TXT build/$(NAME)/card/FILMBACK/FILMS/
	cp tools/READ-ME-FIRST.txt build/$(NAME)/
	cp films/LICENSE.md build/$(NAME)/LICENSE-films.md
	cp films/SHIPPED.TXT build/$(NAME)/films-known.txt
	$(PY) camera/release.py about Filmback any > build/$(NAME)/VERSION.TXT
	cd build && find $(NAME) -type f | sort | zip -q -X $(NAME).zip -@
	$(PY) camera/release.py check build/$(NAME).zip
	@echo "build/$(NAME).zip"
test:
	$(PY) tools/check.py $(CAMERAS)
standard:
	$(PY) tools/standard.py $(CAMERAS)
match:
	$(PY) match/match.py test
	$(PY) match/match.py blind
look:
	$(PY) tools/look.py $(CAMERAS)
site:
	sh lab/build.sh build/site $(if $(PINNED),--pinned)
test-lab:
	$(PY) lab/test.py $(if $(PINNED),--pinned)
ROLL := $(wildcard ../filmback-eosr/build/screens/roll/*.CR3)
screens: site
	node lab/ui.cjs build/site $(ROLL) --shots docs/screenshots
