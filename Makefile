# Telemetry Split-Doc V1.1 -- Six Editorial Verbs + Test Runner
# Example: make render-draft E=examples/demo-minimal/episode.js O=demo_draft.mp4

E ?= examples/demo-minimal/episode.js
O ?= output.mp4
V ?= output.mp4
A ?= examples/demo-minimal/assets/narration_10s.mp3

.PHONY: setup verify render render-draft proof analyze test

setup:
	bash core/scripts/setup.sh

verify:
	node core/scripts/verify_episode.mjs --episode=$(E)

render:
	node core/scripts/render.mjs --episode=$(E) --out=$(O)

render-draft:
	node core/scripts/render.mjs --episode=$(E) --out=$(O) --draft

proof:
	python3 core/scripts/make_proof_sheet.py --video=$(V) --out=proof_sheet.png

analyze:
	python3 core/scripts/analyze_audio.py $(A)

test:
	node --test tests/*.spec.mjs
	python3 -m unittest discover -s tests -p "test_*.py" -v
	python3 tests/golden/run_golden.py --verify
