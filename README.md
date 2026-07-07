# Automação de Emissão de Certidão Negativa - SEFAZ/BA

<p align="center">
  <img src="./docs/sefaz-ba.gif" alt="Demonstração da automação" width="700">
</p>

<p align="center">
Automação em <strong>Python</strong> para emissão da <strong>Certidão Negativa de Débitos Tributários</strong> da Secretaria da Fazenda do Estado da Bahia (SEFAZ/BA), utilizando <strong>Playwright</strong> para preenchimento automático do formulário e download do PDF.
</p>

---

## ✨ Funcionalidades

- Consulta por **CNPJ**
- Preenchimento automático do formulário
- Navegação automática pelo portal
- Download automático da certidão em PDF
- Salvamento do arquivo utilizando o nome original fornecido pelo portal
- Execução em modo Headless
- Logs detalhados durante toda a execução

---

## 📷 Fluxo da automação

```text
Portal SEFAZ/BA
        │
        ▼
Página inicial
        │
        ▼
Preenche o CNPJ
        │
        ▼
Clica em Imprimir
        │
        ▼
Portal gera o PDF
        │
        ▼
Download automático
        │
        ▼
Salva o arquivo
```

---

## 📦 Estrutura

```text
.
├── downloads_sefaz_ba/
│   └── certidao.pdf
│
├── docs/
│   └── sefaz-ba.gif
│
├── sefaz_ba_certidao.py
├── requirements.txt
└── README.md
```

---

## 📋 Pré-requisitos

Antes de executar a automação é necessário possuir:

- Python 3.11+
- Playwright
- Chromium instalado
- Ambiente virtual (recomendado)

---

## 🚀 Instalação

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Instale o navegador utilizado pelo Playwright:

```bash
playwright install chromium
```

Em servidores Linux também pode ser necessário executar:

```bash
playwright install-deps chromium
```

---

## ▶️ Como executar

Defina o CNPJ desejado no arquivo principal:

```python
CNPJ = "10.592.019/0001-28"
```

Execute:

```bash
python sefaz_ba_certidao.py
```

---

## 📄 Resultado

Após a emissão da certidão, o arquivo será salvo automaticamente em:

```text
downloads_sefaz_ba/
└── <nome_do_pdf_fornecido_pelo_portal>.pdf
```

O nome do arquivo é preservado exatamente como disponibilizado pelo portal da SEFAZ/BA.

---

## 🛠️ Tecnologias

- Python 3.11+
- Playwright
- Chromium
- Sync API (Playwright)

---

## ✅ Recursos implementados

| Recurso | Status |
|---------|:------:|
| Consulta por CNPJ | ✅ |
| Preenchimento automático | ✅ |
| Navegação automática | ✅ |
| Download automático do PDF | ✅ |
| Preservação do nome original do arquivo | ✅ |
| Execução Headless | ✅ |
| Logs detalhados | ✅ |

---

## ⚠️ Observações

> [!WARNING]
> Esta automação depende da estrutura atual do portal da Secretaria da Fazenda do Estado da Bahia (SEFAZ/BA). Alterações no HTML, nos seletores da página ou no fluxo de emissão poderão exigir adaptações no código.

O download é realizado utilizando a API nativa de downloads do Playwright (`expect_download`), garantindo que o arquivo seja capturado diretamente durante a emissão da certidão e salvo automaticamente na pasta de destino.

---

## 📄 Licença

Este projeto foi desenvolvido para utilização em projetos corporativos e automação de processos internos.
