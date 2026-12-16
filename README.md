# ARA 277 · Pequenos Negócios em Rede

![Demo do ARA 277](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 277">

> **A vitrine do bairro, com parceiros de verdade.**

Agente local que monta a vitrine dos pequenos negócios da rua, pontua parcerias entre eles (categorias complementares, mesmo bairro, troca de “oferece × procura”, público comum e alcances equilibrados) e propõe rodadas de divulgação mútua — sem mandar a lista de ninguém para a nuvem.

![Print da interface](assets/print.png)

![Gráfico da demo](assets/grafico.svg)

## O que faz

- **Vitrine local** ordenada por alcance, com categoria, bairro, público, o que oferece e o que procura.
- **Parcerias pontuadas** de 0 a 100 com os motivos de cada nota, para conversar com o vizinho certo primeiro.
- **Plano de divulgação mútua** em rodadas semanais entre os melhores pares.
- **Alertas** de cadastro incompleto e categoria saturada.
- Comando principal: `./bin/ara277 analisar exemplo/rede.json`.

## Exemplo conferido (demo determinística offline)

```text
ARA 277 · Pequenos Negócios em Rede — demo offline (dados fictícios)
Data de referência: 2026-12-16 · 6 negócios · 15 pares · 3 bairros · alcance somado 2480

Vitrine local (por alcance):
  - Padaria Trigo Bom (alimentação, Centro) — alcance 620; oferece: vitrine no balcão e degustação; procura: flores para mesas e fotos dos produtos
  - Café Aroma (cafeteria, Vila Nova) — alcance 530; oferece: mesas para oficina e degustação; procura: cartazes e flores para mesas
  - Foto Lume (fotografia, Centro) — alcance 410; oferece: fotos dos produtos; procura: vitrine no balcão
  - Florista Pétala (flores, Centro) — alcance 340; oferece: flores para mesas; procura: vitrine e degustação para clientes
  - Bike do Zé (bicicletas, Jardim Sul) — alcance 300; oferece: revisão para entregadores; procura: cartazes e vitrine
  - Papelaria Traço (papelaria, Vila Nova) — alcance 280; oferece: cartazes e embalagens; procura: fotos dos produtos

Melhores parcerias:
  - Padaria Trigo Bom × Florista Pétala: 100/100 — categorias complementares; mesmo bairro; Padaria Trigo Bom oferece o que Florista Pétala procura; Florista Pétala oferece o que Padaria Trigo Bom procura; público em comum
  - Padaria Trigo Bom × Foto Lume: 100/100 — categorias complementares; mesmo bairro; Padaria Trigo Bom oferece o que Foto Lume procura; Foto Lume oferece o que Padaria Trigo Bom procura; público em comum; alcances equilibrados
  - Papelaria Traço × Café Aroma: 93/100 — categorias complementares; mesmo bairro; Papelaria Traço oferece o que Café Aroma procura; público em comum
  - Florista Pétala × Foto Lume: 77/100 — categorias complementares; mesmo bairro; público em comum; alcances equilibrados
  - Florista Pétala × Café Aroma: 75/100 — categorias complementares; Florista Pétala oferece o que Café Aroma procura; Café Aroma oferece o que Florista Pétala procura; alcances equilibrados

Plano de divulgação mútua:
  - Semana 1: Padaria Trigo Bom divulga Florista Pétala na vitrine e no balcão; Florista Pétala retribui na semana seguinte.
  - Semana 2: Padaria Trigo Bom divulga Foto Lume na vitrine e no balcão; Foto Lume retribui na semana seguinte.
  - Semana 3: Papelaria Traço divulga Café Aroma na vitrine e no balcão; Café Aroma retribui na semana seguinte.
  - Semana 4: Florista Pétala divulga Foto Lume na vitrine e no balcão; Foto Lume retribui na semana seguinte.
```

## Como rodar

Só biblioteca padrão da linguagem, zero dependências de rede.

```sh
./bin/ara277 demo
./bin/ara277 --version
./bin/ara277 serve        # http://127.0.0.1:2770
make test
make check
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara277","porta":2770}`
- `GET /api/demo` → resultado completo da demo em JSON
- `POST /api/parcerias` → analisa o JSON enviado no corpo e devolve o resultado

## Privacidade

Local e privado: servidor só em `127.0.0.1:2770`, sem CDN, sem telemetria e sem rede externa. Comunicação externa só aconteceria com endereço ou credencial que o próprio usuário indicasse — por padrão tudo é análise/simulação local determinística offline. Segredos ou tokens na entrada são mascarados na saída e nunca ecoados por inteiro. Dados de exemplo são fictícios.


## Testes

`make check` roda a suíte, regenera o gráfico em temporário e confere byte a byte com `assets/grafico.svg`, além da demo e do comando principal no exemplo.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
