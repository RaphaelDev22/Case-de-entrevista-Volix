from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, WebDriverException, NoSuchElementException
import json
import time
import re


BASE_URL = "https://www.centauro.com.br"
NEXT_DATA_VERSION = "1.109.3"

SEARCH_TERMS = [
    "camiseta nike",
    "tenis adidas",
    "chuteira society",
    "mochila esportiva",
    "bola futebol",
]

PAGES_PER_TERM = 2


def slugify_search_term(search_term: str) -> str:
    slug = search_term.strip().lower()
    slug = slug.replace(" ", "-")
    slug = re.sub(r"[^a-z0-9\-]", "", slug)
    slug = re.sub(r"-+", "-", slug)
    return slug


def build_search_url(search_term: str, page: int) -> str:
    slug = slugify_search_term(search_term)

    url = (
        f"{BASE_URL}/_next/data/{NEXT_DATA_VERSION}/busca/"
        f"{slug}.json?searchSlug={slug}"
    )

    if page > 1:
        url += f"&page={page}"

    return url


def create_driver() -> webdriver.Chrome:
    options = Options()

    # Primeiro rode visível.
    # Depois que funcionar, pode testar:
    # options.add_argument("--headless=new")

    options.add_argument("--start-maximized")
    options.add_argument("--window-size=1366,768")

    options.add_argument(
        "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/125.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(30)

    return driver


def get_json_with_selenium(driver: webdriver.Chrome, url: str) -> dict | None:
    try:
        driver.get(url)

    except TimeoutException:
        print("[ERRO] Timeout na requisição")
        print("URL:", url)
        return None

    except WebDriverException as error:
        print("[ERRO] Erro no Selenium/WebDriver")
        print("URL:", url)
        print("Detalhe:", error)
        return None

    time.sleep(5)

    try:
        body_text = driver.find_element(By.TAG_NAME, "body").text.strip()

    except NoSuchElementException:
        print("[ERRO] Body não encontrado")
        print("URL:", url)
        return None

    if not body_text:
        print("[ERRO] Resposta vazia do servidor")
        print("URL:", url)
        return None

    if "Access Denied" in body_text or body_text.startswith("<") or "<HTML>" in body_text.upper():
        print("[ERRO] HTML inesperado ou bloqueio recebido")
        print("URL:", url)
        print(body_text[:500])
        return None

    try:
        return json.loads(body_text)

    except json.JSONDecodeError:
        print("[ERRO] Resposta não é JSON válido")
        print("URL:", url)
        print(body_text[:500])
        return None


def normalize_product_url(product_url: str | None) -> str | None:
    if not product_url:
        return None

    if product_url.startswith("http"):
        return product_url

    if product_url.startswith("/"):
        return BASE_URL + product_url

    return BASE_URL + "/" + product_url


def normalize_image_url(image_url: str | None) -> str | None:
    if not image_url:
        return None

    if image_url.startswith("http"):
        return image_url

    if image_url.startswith("//"):
        return "https:" + image_url

    if image_url.startswith("/"):
        return BASE_URL + image_url

    return image_url


def find_image_url(product: dict) -> str | None:
    possible_keys = [
        "image",
        "imageUrl",
        "image_url",
        "thumbnail",
        "thumbnailUrl",
        "photo",
        "picture",
        "urlImage",
        "img",
    ]

    for key in possible_keys:
        value = product.get(key)

        if isinstance(value, str) and value:
            return normalize_image_url(value)

    possible_list_keys = [
        "images",
        "imageList",
        "pictures",
        "medias",
        "media",
    ]

    for key in possible_list_keys:
        value = product.get(key)

        if isinstance(value, list) and len(value) > 0:
            first = value[0]

            if isinstance(first, str):
                return normalize_image_url(first)

            if isinstance(first, dict):
                for image_key in possible_keys + ["url", "src"]:
                    image_value = first.get(image_key)

                    if isinstance(image_value, str) and image_value:
                        return normalize_image_url(image_value)

    return None


def is_product_dict(obj: dict) -> bool:
    has_name = bool(obj.get("name"))
    has_url = bool(obj.get("url"))

    return has_name and has_url


def extract_products_from_json(data: dict, search_term: str, page: int) -> list[dict]:
    products = []

    def walk(obj):
        if isinstance(obj, dict):
            if is_product_dict(obj):
                price = obj.get("price")
                image_url = find_image_url(obj)

                if price is None:
                    print("[AVISO] Produto sem preço:", obj.get("name"))

                if image_url is None:
                    print("[AVISO] Produto sem imagem:", obj.get("name"))

                product = {
                    "search_term": search_term,
                    "page": page,
                    "name": obj.get("name"),
                    "price": price,
                    "url": normalize_product_url(obj.get("url")),
                    "image": image_url,
                }

                products.append(product)

            for value in obj.values():
                walk(value)

        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(data)

    return products


def remove_duplicates(products: list[dict]) -> list[dict]:
    seen = set()
    unique_products = []

    for product in products:
        key = product.get("url") or product.get("name")

        if not key:
            continue

        if key in seen:
            continue

        seen.add(key)
        unique_products.append(product)

    return unique_products


def main():
    driver = create_driver()

    all_products = []
    errors = []

    try:
        for search_term in SEARCH_TERMS:
            print("=" * 100)
            print("BUSCANDO:", search_term)

            for page in range(1, PAGES_PER_TERM + 1):
                url = build_search_url(search_term, page)

                print("-" * 100)
                print("Página:", page)
                print("URL:", url)

                data = get_json_with_selenium(driver, url)

                if data is None:
                    errors.append({
                        "search_term": search_term,
                        "page": page,
                        "url": url,
                        "error": "Falha ao carregar JSON",
                    })
                    continue

                products = extract_products_from_json(data, search_term, page)

                print("Produtos encontrados:", len(products))

                all_products.extend(products)

                time.sleep(2)

    finally:
        driver.quit()

    all_products = remove_duplicates(all_products)

    with open("produtos_centauro.json", "w", encoding="utf-8") as file:
        json.dump(all_products, file, ensure_ascii=False, indent=2)

    with open("erros_centauro.json", "w", encoding="utf-8") as file:
        json.dump(errors, file, ensure_ascii=False, indent=2)

    print("=" * 100)
    print("COLETA FINALIZADA")
    print("Total de produtos únicos:", len(all_products))
    print("Total de erros:", len(errors))
    print("Arquivo salvo: produtos_centauro.json")
    print("Arquivo salvo: erros_centauro.json")

    print("\nAmostra:")
    for product in all_products[:5]:
        print(product)


if __name__ == "__main__":
    main()