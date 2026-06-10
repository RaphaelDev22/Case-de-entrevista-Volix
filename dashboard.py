import json
import pandas as pd
import streamlit as st
import plotly.express as px


st.set_page_config(
    page_title="Dashboard Centauro",
    page_icon="📊",
    layout="wide",
)


def normalize_image_url(image_url):
    """
    Corrige imagens que vêm assim:
    //imgcentauro-a.akamaihd.net/230x230/9973WK83A7.jpg

    Para:
    https://imgcentauro-a.akamaihd.net/230x230/9973WK83A7.jpg
    """

    if pd.isna(image_url) or not image_url:
        return None

    image_url = str(image_url).strip()

    if image_url.startswith("//"):
        return "https:" + image_url

    if image_url.startswith("http"):
        return image_url

    if image_url.startswith("/"):
        return "https://www.centauro.com.br" + image_url

    return image_url


def normalize_product_url(product_url):
    if pd.isna(product_url) or not product_url:
        return None

    product_url = str(product_url).strip()

    if product_url.startswith("http"):
        return product_url

    if product_url.startswith("/"):
        return "https://www.centauro.com.br" + product_url

    return "https://www.centauro.com.br/" + product_url


def format_price(value):
    if pd.isna(value):
        return "Não informado"

    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


@st.cache_data
def load_products():
    try:
        with open("produtos_centauro.json", "r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        st.error("Arquivo produtos_centauro.json não encontrado. Rode primeiro o scraper.")
        return pd.DataFrame()

    except json.JSONDecodeError:
        st.error("Erro ao ler produtos_centauro.json. O arquivo não está em formato JSON válido.")
        return pd.DataFrame()

    df = pd.DataFrame(data)

    if df.empty:
        return df

    expected_columns = ["search_term", "page", "name", "price", "url", "image"]

    for column in expected_columns:
        if column not in df.columns:
            df[column] = None

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["image"] = df["image"].apply(normalize_image_url)
    df["url"] = df["url"].apply(normalize_product_url)

    return df


df = load_products()

st.title("Dashboard de Produtos - Centauro")

if df.empty:
    st.warning("Nenhum produto encontrado.")
    st.stop()


total_products = len(df)
total_terms = df["search_term"].nunique()
avg_price = df["price"].mean()
without_price = df["price"].isna().sum()
without_image = df["image"].isna().sum()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total de produtos", total_products)
col2.metric("Buscas", total_terms)
col3.metric("Preço médio", format_price(avg_price))
col4.metric("Sem preço", without_price)
col5.metric("Sem imagem", without_image)

st.divider()


st.sidebar.header("Filtros")

terms = sorted(df["search_term"].dropna().unique())

selected_terms = st.sidebar.multiselect(
    "Termos de busca",
    options=terms,
    default=terms,
)

only_without_price = st.sidebar.checkbox("Mostrar apenas produtos sem preço")
only_without_image = st.sidebar.checkbox("Mostrar apenas produtos sem imagem")

search_name = st.sidebar.text_input("Buscar por nome do produto")

filtered_df = df.copy()

if selected_terms:
    filtered_df = filtered_df[filtered_df["search_term"].isin(selected_terms)]

if only_without_price:
    filtered_df = filtered_df[filtered_df["price"].isna()]

if only_without_image:
    filtered_df = filtered_df[filtered_df["image"].isna()]

if search_name:
    filtered_df = filtered_df[
        filtered_df["name"]
        .fillna("")
        .str.contains(search_name, case=False, na=False)
    ]

if filtered_df.empty:
    st.warning("Nenhum produto encontrado com os filtros atuais.")
    st.stop()


st.subheader("Métricas filtradas")

valid_prices = filtered_df["price"].dropna()

filtered_total = len(filtered_df)
filtered_avg = valid_prices.mean() if not valid_prices.empty else None
filtered_min = valid_prices.min() if not valid_prices.empty else None
filtered_max = valid_prices.max() if not valid_prices.empty else None

fcol1, fcol2, fcol3, fcol4 = st.columns(4)

fcol1.metric("Produtos filtrados", filtered_total)
fcol2.metric("Preço médio", format_price(filtered_avg))
fcol3.metric("Menor preço", format_price(filtered_min))
fcol4.metric("Maior preço", format_price(filtered_max))

st.divider()


left, right = st.columns(2)

with left:
    st.subheader("Quantidade por termo")

    count_by_term = (
        filtered_df
        .groupby("search_term")
        .size()
        .reset_index(name="quantidade")
        .sort_values("quantidade", ascending=False)
    )

    fig_count = px.bar(
        count_by_term,
        x="search_term",
        y="quantidade",
        text="quantidade",
    )

    fig_count.update_layout(
        xaxis_title="Termo de busca",
        yaxis_title="Quantidade",
    )

    st.plotly_chart(fig_count, use_container_width=True)


with right:
    st.subheader("Preço médio por termo")

    avg_by_term = (
        filtered_df
        .dropna(subset=["price"])
        .groupby("search_term")["price"]
        .mean()
        .reset_index()
        .sort_values("price", ascending=False)
    )

    if avg_by_term.empty:
        st.info("Não há preços disponíveis para calcular média.")
    else:
        fig_avg = px.bar(
            avg_by_term,
            x="search_term",
            y="price",
            text="price",
        )

        fig_avg.update_traces(
            texttemplate="R$ %{text:.2f}",
            textposition="outside",
        )

        fig_avg.update_layout(
            xaxis_title="Termo de busca",
            yaxis_title="Preço médio",
        )

        st.plotly_chart(fig_avg, use_container_width=True)


st.divider()


st.subheader("Distribuição de preços")

price_df = filtered_df.dropna(subset=["price"])

if price_df.empty:
    st.info("Não há produtos com preço para exibir a distribuição.")
else:
    fig_hist = px.histogram(
        price_df,
        x="price",
        nbins=20,
    )

    fig_hist.update_layout(
        xaxis_title="Preço",
        yaxis_title="Quantidade de produtos",
    )

    st.plotly_chart(fig_hist, use_container_width=True)


st.divider()


st.subheader("Top 10 mais caros")

top_expensive = (
    filtered_df
    .dropna(subset=["price"])
    .sort_values("price", ascending=False)
    .head(10)
    .copy()
)

if top_expensive.empty:
    st.info("Não há produtos com preço.")
else:
    top_expensive["price_formatted"] = top_expensive["price"].apply(format_price)

    st.dataframe(
        top_expensive[["search_term", "name", "price_formatted", "url"]],
        use_container_width=True,
        column_config={
            "search_term": "Termo",
            "name": "Produto",
            "price_formatted": "Preço",
            "url": st.column_config.LinkColumn("URL"),
        },
        hide_index=True,
    )


st.divider()


st.subheader("Top 10 mais baratos")

top_cheap = (
    filtered_df
    .dropna(subset=["price"])
    .sort_values("price", ascending=True)
    .head(10)
    .copy()
)

if top_cheap.empty:
    st.info("Não há produtos com preço.")
else:
    top_cheap["price_formatted"] = top_cheap["price"].apply(format_price)

    st.dataframe(
        top_cheap[["search_term", "name", "price_formatted", "url"]],
        use_container_width=True,
        column_config={
            "search_term": "Termo",
            "name": "Produto",
            "price_formatted": "Preço",
            "url": st.column_config.LinkColumn("URL"),
        },
        hide_index=True,
    )


st.divider()


st.subheader("Tabela completa")

table_df = filtered_df.copy()
table_df["price_formatted"] = table_df["price"].apply(format_price)

st.dataframe(
    table_df[["search_term", "page", "name", "price_formatted", "url", "image"]],
    use_container_width=True,
    column_config={
        "search_term": "Termo",
        "page": "Página",
        "name": "Produto",
        "price_formatted": "Preço",
        "url": st.column_config.LinkColumn("URL do produto"),
        "image": st.column_config.LinkColumn("URL da imagem"),
    },
    hide_index=True,
)


st.divider()


st.subheader("Cards dos produtos")

limit_cards = st.slider(
    "Quantidade de cards para exibir",
    min_value=5,
    max_value=100,
    value=30,
    step=5,
)

for _, product in filtered_df.head(limit_cards).iterrows():
    with st.container():
        col_img, col_info = st.columns([1, 4])

        with col_img:
            image_url = normalize_image_url(product.get("image"))

            if image_url:
                try:
                    st.image(image_url, width=130)
                except Exception:
                    st.write("Imagem indisponível")
                    st.caption(image_url)
            else:
                st.write("Sem imagem")

        with col_info:
            product_name = product.get("name") or "Produto sem nome"

            st.markdown(f"### {product_name}")
            st.write(f"**Termo buscado:** {product.get('search_term')}")
            st.write(f"**Página:** {product.get('page')}")

            price = product.get("price")

            if pd.notna(price):
                st.write(f"**Preço:** {format_price(price)}")
            else:
                st.write("**Preço:** Não informado")

            product_url = normalize_product_url(product.get("url"))

            if product_url:
                st.link_button("Ver produto", product_url)

        st.divider()