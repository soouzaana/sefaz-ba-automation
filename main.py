from playwright.sync_api import sync_playwright
import os

URL = "https://servicos.sefaz.ba.gov.br/sistemas/DSCRE/Modulos/Publico/EmissaoCertidao.aspx"
CNPJ = "10.592.019/0001-28"
PASTA_SAIDA = os.path.join(os.getcwd(), "downloads_sefaz_ba")


def rodar():
    os.makedirs(PASTA_SAIDA, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        print(f"[1/4] Acessando {URL}")
        page.goto(URL, wait_until="networkidle")

        print(f"[2/4] Preenchendo CNPJ: {CNPJ}")
        campo_cnpj = page.locator("#PHConteudo_TxtNumCNPJ")
        campo_cnpj.fill("")
        campo_cnpj.fill(CNPJ)
        campo_cnpj.press("Tab")

        print("[3/4] Clicando em Imprimir e aguardando download...")
        with page.expect_download(timeout=30000) as download_info:
            page.locator("#PHConteudo_btnImprimir").click()

        download = download_info.value
        caminho_final = os.path.join(PASTA_SAIDA, download.suggested_filename)
        download.save_as(caminho_final)

        print(f"[4/4] PDF salvo em: {caminho_final}")

        browser.close()


if __name__ == "__main__":
    rodar()
