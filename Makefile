.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara277 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara277 demo

grafico:
	./bin/ara277 grafico assets/grafico.svg

serve:
	./bin/ara277 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara277 grafico /tmp/grafico-277.svg
	diff assets/grafico.svg /tmp/grafico-277.svg
	./bin/ara277 demo > /dev/null
	./bin/ara277 analisar exemplo/rede.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
