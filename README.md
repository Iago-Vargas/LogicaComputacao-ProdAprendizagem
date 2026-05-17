# Produto de Aprendizagem 01 - Algoritmo de Selecao Inteligente

Projeto desenvolvido para a disciplina de **Logica para Computacao**.

Alunos:

- Vicenzo de Souza
- Iago Vargas de Oliveira

## Apresentacao do Projeto

Professor, neste trabalho criamos um sistema web em **Python com Django** para
resolver o desafio proposto no PDF **"Algoritmo de Selecao Inteligente"**.

A ideia do projeto e simular a consultoria **DataRecruit AI**, que recebeu uma
base com 50 candidatos e precisa automatizar a triagem usando operadores logicos
e condicionais. Em vez de fazer somente um script simples no terminal, tambem
montamos uma tela web para visualizar melhor os resultados e exportar cada
desafio em PDF.

Mesmo usando Django, o foco principal continua sendo a logica pedida no trabalho:
percorrer a lista de candidatos, aplicar as condicoes e mostrar quem passou em
cada regra.

## Importante: nao utilizamos SQL

Este projeto **nao utiliza banco de dados SQL para guardar os candidatos**.

A base de dados esta em memoria, no arquivo:

```text
triagem/data.py
```

Fizemos assim porque o PDF entrega uma base fixa com 50 candidatos, e o objetivo
da atividade e praticar logica de programacao. Entao ficou mais simples e mais
transparente deixar os dados em uma lista de dicionarios Python.

O arquivo `db.sqlite3` pode aparecer porque o Django cria essa estrutura padrao,
mas os candidatos e os resultados do trabalho nao dependem dele.

## Pontos do PDF que foram atendidos

### Trabalho em dupla

O trabalho foi realizado pelos alunos:

- Vicenzo de Souza
- Iago Vargas de Oliveira

### Tecnologia livre

Utilizamos **Python** e **Django**, que se encaixam na proposta do PDF, pois ele
permite Python, VS Code, Google Colab ou outra ferramenta de processamento de
dados.

### Base com 50 candidatos

A base completa com os 50 candidatos foi cadastrada em `triagem/data.py`.

Cada candidato possui:

- ID
- Nome
- Idade
- Anos de experiencia
- Curso tecnico completo
- Dominio de ingles

### Percorrer a lista de candidatos

As regras percorrem a lista de candidatos usando compreensao de listas em Python.
As funcoes principais ficam em:

```text
triagem/services.py
```

### Exibir ID e nome dos aprovados

O sistema mostra o **ID** e o **Nome** dos candidatos aprovados em cada desafio.

Isso aparece de duas formas:

- Na tela web principal.
- No terminal, usando o comando `python manage.py mostrar_resultados`.

### Usar operadores logicos e condicionais

Foram usados os operadores pedidos:

- `and` para o operador E.
- `or` para o operador OU.
- Condicional `if/else` para classificar os candidatos como senior ou junior.

## Desafios implementados

### Desafio 1 - Triagem de Qualificacao Tecnica

Regra do PDF:

```text
Maioridade legal E curso tecnico completo
```

No codigo:

```python
idade >= 18 and tecnico
```

Aqui usamos o operador **E**. O candidato so passa se as duas condicoes forem
verdadeiras.

### Desafio 2 - Expansao de Talentos Internacionais

Regra do PDF:

```text
Minimo 3 anos de experiencia OU dominio de ingles
```

No codigo:

```python
experiencia >= 3 or ingles
```

Aqui usamos o operador **OU**. O candidato passa se tiver experiencia suficiente
ou se tiver dominio de ingles.

### Desafio 3 - Filtro de Potencial Jovem

Regra do PDF:

```text
Menos de 25 anos E alguma qualificacao
```

A qualificacao pode ser:

- Curso tecnico completo.
- Experiencia minima de 1 ano.

No codigo:

```python
idade < 25 and (tecnico or experiencia >= 1)
```

Neste desafio usamos logica combinada. Os parenteses sao importantes para deixar
claro que primeiro verificamos se existe alguma qualificacao, e depois juntamos
isso com a idade menor que 25 anos.

### Desafio 4 - Classificacao Salarial

Regra do PDF:

```text
SE experiencia > 5 anos, categoria SENIOR
SENAO, categoria JUNIOR
```

No codigo do sistema usamos os textos com acento, como aparece no PDF:

```python
"SÊNIOR" if experiencia > 5 else "JÚNIOR"
```

Neste desafio todos os candidatos aparecem, mas cada um recebe uma categoria.

## Funcionalidades extras

Além do que foi pedido no PDF, adicionamos uma tela web para facilitar a
visualizacao.

Na tela principal e possivel:

- Ver o total de candidatos analisados.
- Ver os resultados dos desafios 1, 2 e 3.
- Ver a classificacao salarial do desafio 4.
- Ver a base completa de candidatos.
- Exportar cada desafio em PDF.

A exportacao em PDF usa JavaScript no navegador com:

- `html2canvas`
- `jsPDF`

Essas bibliotecas tiram uma captura da area do desafio e geram um PDF para
baixar.

## Estrutura principal do projeto

```text
ProdutoAprendizagem01/
|-- datarecruit/
|   |-- settings.py
|   `-- urls.py
|-- triagem/
|   |-- data.py
|   |-- services.py
|   |-- views.py
|   |-- tests.py
|   |-- management/
|   |   `-- commands/
|   |       `-- mostrar_resultados.py
|   |-- static/
|   |   `-- triagem/
|   |       |-- styles.css
|   |       `-- export-pdf.js
|   `-- templates/
|       `-- triagem/
|           `-- index.html
|-- manage.py
|-- requirements.txt
`-- README.md
```

## Como clonar o repositorio

No terminal, escolha uma pasta do seu computador e execute:

```bash
git clone URL_DO_REPOSITORIO
```

Depois entre na pasta do projeto:

```bash
cd ProdutoAprendizagem01
```

Se o repositorio tiver uma pasta acima, por exemplo `LogicaParaComputacao`, entre
na pasta onde esta o arquivo `manage.py`.

## Como rodar localmente no Windows

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
.venv\Scripts\activate
```

Instale as dependencias:

```bash
pip install -r requirements.txt
```

Rode o servidor:

```bash
python manage.py runserver
```

Depois acesse no navegador:

```text
http://127.0.0.1:8000/
```

## Como rodar localmente no Linux ou macOS

Crie o ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale as dependencias:

```bash
pip install -r requirements.txt
```

Rode o servidor:

```bash
python manage.py runserver
```

Acesse:

```text
http://127.0.0.1:8000/
```

## Como executar a saida em console

O PDF pede que o programa exiba em tela/console o ID e o Nome dos candidatos
aprovados em cada desafio.

Para executar essa versao em console:

```bash
python manage.py mostrar_resultados
```

Esse comando mostra:

- Aprovados no desafio 1.
- Aprovados no desafio 2.
- Aprovados no desafio 3.
- Classificacao senior/junior no desafio 4.

## Como rodar os testes

Para confirmar que as regras continuam corretas:

```bash
python manage.py test
```

Os testes verificam:

- Se a base possui 50 candidatos.
- Se o desafio 1 aplica corretamente o operador E.
- Se o desafio 2 aplica corretamente o operador OU.
- Se o desafio 3 aplica corretamente a logica combinada.
- Se o desafio 4 classifica corretamente senior e junior.

## Observacao final

Este projeto foi feito com a ideia de deixar o raciocinio visivel. Por isso, a
regra de cada desafio foi separada em funcoes, a base ficou em um arquivo
proprio e adicionamos comentarios explicando as partes principais.

Assim, alem de entregar o resultado pedido, tambem conseguimos mostrar como a
logica foi organizada dentro de um projeto Django.
