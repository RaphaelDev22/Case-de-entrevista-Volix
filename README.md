# Centauro Product Scraper Dashboard

Projeto de web scraping e análise de produtos da Centauro, utilizando **Selenium**, **Python**, **Pandas**, **Streamlit** e **Plotly**.

O projeto coleta dados de produtos diretamente das rotas JSON utilizadas pela aplicação da Centauro e gera um dashboard interativo com métricas de preço, quantidade de produtos, produtos sem preço, produtos sem imagem, ranking dos mais caros e mais baratos, além de visualização em cards.

---

## Objetivo do projeto

Este projeto foi desenvolvido para praticar e demonstrar conhecimentos em:

- Web scraping com Selenium;
- Extração de dados de endpoints JSON;
- Tratamento de cenários de falha;
- Limpeza e normalização de dados;
- Análise de dados com Pandas;
- Criação de dashboard interativo com Streamlit;
- Visualização de métricas com Plotly;
- Organização de projeto Python para portfólio.

---

## Tecnologias utilizadas

- Python
- Selenium
- Streamlit
- Pandas
- Plotly
- JSON

---

## Como funciona

O scraper acessa URLs internas da aplicação da Centauro no seguinte formato:

```text
https://www.centauro.com.br/_next/data/1.109.3/busca/camisa-nike.json?searchSlug=camisa-nike