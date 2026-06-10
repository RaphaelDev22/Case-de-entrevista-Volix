# SCRAPPING_ENTREVISTA

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge\&logo=python)
![Selenium](https://img.shields.io/badge/Selenium-Web%20Scraping-green?style=for-the-badge\&logo=selenium)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge\&logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple?style=for-the-badge\&logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Data%20Visualization-darkblue?style=for-the-badge\&logo=plotly)

<img src="imagem.png" alt="Dashboard Centauro Product Scraper">

> Projeto de web scraping e dashboard interativo para análise de produtos da Centauro.
> A aplicação coleta produtos por termos de busca, trata os dados extraídos e apresenta métricas em um dashboard criado com Streamlit.

---

## 📌 Sobre o projeto

O **SCRAPPING_ENTREVISTA** é um projeto em Python desenvolvido para coletar dados de produtos da Centauro utilizando **Selenium** e exibir os resultados em um dashboard interativo.

Durante os testes, requisições diretas com `requests` retornaram erro `403 Access Denied`. Por esse motivo, o projeto utiliza Selenium para acessar as rotas JSON como um navegador real, capturar os dados retornados e processar as informações dos produtos.

Após a coleta, os produtos são salvos em um arquivo JSON e utilizados pelo dashboard para gerar métricas, gráficos, rankings e cards visuais.

---

## 📊 Como funciona

O fluxo do projeto é:

```text
Termos de busca
      ↓
Geração automática das URLs da Centauro
      ↓
Coleta dos dados com Selenium
      ↓
Tratamento e normalização dos produtos
      ↓
Geração do arquivo produtos_centauro.json
      ↓
Dashboard interativo com Streamlit
```

---

## 🚧 Ajustes e melhorias

O projeto já possui as principais funcionalidades implementadas, mas ainda pode evoluir com novas melhorias:

* [x] Coleta de produtos com Selenium
* [x] Busca por múltiplos termos
* [x] Coleta de múltiplas páginas por termo
* [x] Tratamento de erros durante a coleta
* [x] Normalização de URLs de produtos
* [x] Normalização de URLs de imagens
* [x] Geração de arquivo JSON com os produtos coletados
* [x] Dashboard com Streamlit
* [x] Métricas gerais dos produtos
* [x] Ranking de produtos mais caros
* [x] Ranking de produtos mais baratos
* [ ] Exportação dos dados para CSV
* [ ] Histórico de preços
* [ ] Banco de dados SQLite ou PostgreSQL
* [ ] Deploy do dashboard
* [ ] Dockerização do projeto
* [ ] API com FastAPI para servir os dados

---

## 💻 Tecnologias utilizadas

As principais tecnologias utilizadas foram:

* **Python**
* **Selenium**
* **Streamlit**
* **Pandas**
* **Plotly**
* **JSON**

---

## 🔎 Como funciona a coleta dos dados

A Centauro utiliza rotas JSON no seguinte formato:

```text
https://www.centauro.com.br/_next/data/1.109.3/busca/camisa-nike.json?searchSlug=camisa-nike
```

Também é possível acessar outras páginas usando o parâmetro `page`:

```text
https://www.centauro.com.br/_next/data/1.109.3/busca/camisa-nike.json?searchSlug=camisa-nike&page=2
```

O scraper monta essas URLs automaticamente com base nos termos configurados.

Exemplo:

```python
"tenis adidas"
```

é convertido para:

```text
tenis-adidas
```

e gera a URL:

```text
https://www.centauro.com.br/_next/data/1.109.3/busca/tenis-adidas.json?searchSlug=tenis-adidas
```

---

## 🛒 Termos pesquisados

Os termos de busca ficam configurados no arquivo:

```text
scraper_centauro.py
```

Na variável:

```python
SEARCH_TERMS = [
    "camiseta nike",
    "tenis adidas",
    "chuteira society",
    "mochila esportiva",
    "bola futebol",
]
```

Para pesquisar outros produtos, basta alterar essa lista.

Exemplo:

```python
SEARCH_TERMS = [
    "camisa flamengo",
    "tenis corrida",
    "bola basquete",
]
```

---

## 📄 Quantidade de páginas coletadas

Por padrão, o scraper coleta duas páginas para cada termo pesquisado:

```python
PAGES_PER_TERM = 2
```

Para coletar mais páginas por termo, altere esse valor:

```python
PAGES_PER_TERM = 5
```

---

## 📦 Dados extraídos

Cada produto coletado possui a seguinte estrutura:

```json
{
  "search_term": "tenis adidas",
  "page": 1,
  "name": "Tênis Adidas Masculino",
  "price": 299.99,
  "url": "https://www.centauro.com.br/tenis-adidas-masculino.html",
  "image": "https://imgcentauro-a.akamaihd.net/230x230/produto.jpg"
}
```

### Campos extraídos

| Campo         | Descrição                              |
| ------------- | -------------------------------------- |
| `search_term` | Termo utilizado na busca               |
| `page`        | Página em que o produto foi encontrado |
| `name`        | Nome do produto                        |
| `price`       | Preço do produto                       |
| `url`         | Link do produto na Centauro            |
| `image`       | URL da imagem do produto               |

---

## 🧯 Tratamento de falhas

O projeto trata os seguintes cenários de falha:

* Timeout na requisição;
* Resposta vazia do servidor;
* HTML inesperado;
* Bloqueio ou erro indireto;
* JSON inválido;
* Produto sem preço;
* Produto sem imagem;
* Mudança parcial na estrutura do JSON;
* Falhas do Selenium ou WebDriver.

Quando uma falha acontece, ela é registrada no arquivo:

```text
erros_centauro.json
```

Assim, o scraper continua executando mesmo que uma busca ou página específica apresente erro.

---

## 📁 Estrutura do projeto

```text
SCRAPPING_ENTREVISTA/
│
├── venv/
├── .gitignore
├── dashboard.py
├── erros_centauro.json
├── main.py
├── produtos_centauro.json
├── README.md
├── requirements.txt
└── scraper_centauro.py
```

Os arquivos abaixo são gerados automaticamente pelo scraper:

```text
produtos_centauro.json
erros_centauro.json
```

Eles representam o resultado da coleta e podem ser ignorados no GitHub, caso o objetivo seja versionar apenas o código.

---

## 💻 Pré-requisitos

Antes de começar, verifique se você possui instalado:

* Python 3.10 ou superior;
* Google Chrome;
* Pip;
* Git;
* Sistema operacional Windows, Linux ou macOS.

Também é recomendado utilizar um ambiente virtual Python.

---

## 🚀 Instalando o projeto

Clone este repositório:

```bash
git clone https://github.com/SEU-USUARIO/SCRAPPING_ENTREVISTA.git
```

Entre na pasta do projeto:

```bash
cd SCRAPPING_ENTREVISTA
```

---

## 🧪 Criando ambiente virtual

### Linux e macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 📥 Instalando dependências

Com o ambiente virtual ativado, instale as dependências:

```bash
pip install -r requirements.txt
```

O arquivo `requirements.txt` deve conter:

```txt
selenium
streamlit
pandas
plotly
```

---

## ☕ Usando o projeto

### 1. Rodar o scraper

Execute:

```bash
python scraper_centauro.py
```

Esse comando coleta os produtos e gera o arquivo:

```text
produtos_centauro.json
```

Caso aconteça algum erro durante a coleta, também será criado:

```text
erros_centauro.json
```

---

### 2. Rodar o dashboard

Depois de gerar o arquivo `produtos_centauro.json`, execute:

```bash
streamlit run dashboard.py
```

O dashboard será aberto no navegador.

Normalmente, o endereço local será:

```text
http://localhost:8501
```

---

## ✅ Ordem correta de execução

Sempre execute primeiro o scraper:

```bash
python scraper_centauro.py
```

Depois execute o dashboard:

```bash
streamlit run dashboard.py
```

Se o dashboard for aberto antes do scraper, o arquivo `produtos_centauro.json` ainda não existirá.

---

## 🖥️ Rodando o Selenium sem abrir janela

O projeto pode rodar o Selenium em modo headless, ou seja, sem abrir a janela do navegador.

No arquivo `scraper_centauro.py`, dentro da função `create_driver()`, use:

```python
options.add_argument("--headless=new")
```

Caso o site bloqueie o modo headless, comente essa linha temporariamente para testar com o navegador visível.

---

## 📈 Métricas do dashboard

O dashboard apresenta as seguintes métricas:

### Total de produtos

Quantidade total de produtos coletados.

### Buscas

Quantidade de termos diferentes pesquisados.

### Preço médio

Média dos preços disponíveis.

Produtos sem preço são ignorados nesse cálculo.

### Sem preço

Quantidade de produtos que vieram sem preço no JSON ou com preço inválido.

### Sem imagem

Quantidade de produtos que vieram sem imagem ou com imagem não identificada.

### Quantidade por termo

Mostra quantos produtos foram coletados para cada termo pesquisado.

### Preço médio por termo

Mostra a média de preço dos produtos encontrados para cada termo.

### Distribuição de preços

Gráfico que mostra a concentração dos produtos por faixa de preço.

### Top 10 mais caros

Lista dos produtos com maiores preços.

### Top 10 mais baratos

Lista dos produtos com menores preços.

### Tabela completa

Tabela com todos os produtos coletados, incluindo termo de busca, página, nome, preço, URL e imagem.

### Cards de produtos

Visualização dos produtos em formato de card, com imagem, nome, preço e botão para acessar o produto.

---

## ⚠️ Problemas comuns

### `produtos_centauro.json` não encontrado

Esse erro acontece quando o dashboard é executado antes do scraper.

Solução:

```bash
python scraper_centauro.py
streamlit run dashboard.py
```

---

### Erro de imagem no Streamlit

Algumas imagens podem vir no formato:

```text
//imgcentauro-a.akamaihd.net/230x230/produto.jpg
```

O dashboard normaliza automaticamente para:

```text
https://imgcentauro-a.akamaihd.net/230x230/produto.jpg
```

---

### `403 Access Denied` com requests

Durante os testes, requisições diretas com `requests` retornaram:

```text
403 Access Denied
```

Por isso o projeto utiliza Selenium para acessar a rota JSON como um navegador real.

---

### ChromeDriver ou navegador incompatível

Se ocorrer erro relacionado ao ChromeDriver, atualize o Google Chrome e o Selenium:

```bash
pip install --upgrade selenium
```

Versões recentes do Selenium conseguem gerenciar o driver automaticamente na maioria dos casos.

---

## 🔧 Personalização

### Alterar termos de busca

Edite no arquivo `scraper_centauro.py`:

```python
SEARCH_TERMS = [
    "camiseta nike",
    "tenis adidas",
    "chuteira society",
    "mochila esportiva",
    "bola futebol",
]
```

---

### Alterar número de páginas

Edite:

```python
PAGES_PER_TERM = 2
```

---

### Alterar versão do Next Data

Caso a Centauro altere a versão da aplicação, atualize:

```python
NEXT_DATA_VERSION = "1.109.3"
```

---

## 📫 Contribuindo

Para contribuir com este projeto, siga estas etapas:

1. Faça um fork deste repositório.
2. Crie uma branch:

```bash
git checkout -b minha-feature
```

3. Faça suas alterações e confirme-as:

```bash
git commit -m "feat: minha nova feature"
```

4. Envie para o seu repositório:

```bash
git push origin minha-feature
```

5. Abra um Pull Request.

---

## 🤝 Colaboradores

<table>
  <tr>
    <td align="center">
      <a href="#" title="Raphael Sousa">
        <img src="https://github.com/identicons/raphael-sousa.png" width="100px;" alt="Foto de Raphael Sousa no GitHub"/><br>
        <sub>
          <b>Raphael Sousa</b>
        </sub>
      </a>
    </td>
  </tr>
</table>

---

## 😄 Seja um dos contribuidores

Quer fazer parte desse projeto?

Faça um fork, implemente uma melhoria e abra um Pull Request.

---

## 📝 Licença

Este projeto está sob licença MIT.

Você pode utilizar, modificar e distribuir este projeto livremente, mantendo os devidos créditos.

---

## ⚖️ Aviso

Este projeto tem finalidade educacional e de portfólio.

Ao realizar scraping em qualquer site, verifique os termos de uso da plataforma, respeite limites de acesso e evite sobrecarregar servidores.

---

## 👨‍💻 Autor

Desenvolvido por **Raphael Sousa**.
