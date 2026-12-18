.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1530 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1530 demo
grafico:
	./bin/ara1530 grafico assets/grafico.svg
serve:
	./bin/ara1530 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1530 grafico /tmp/ara1530-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1530-grafico-check.svg
	./bin/ara1530 demo > /dev/null
	./bin/ara1530 plan exemplo/documentos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
