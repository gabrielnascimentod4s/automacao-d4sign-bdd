# Automação D4Sign - BDD com Playwright e Behave

PARA INICIAR OS TESTES, FAÇA UM COFRE COM O NOME "PLAYWRIGHT"

Este projeto contém testes automatizados para a plataforma de assinaturas eletrônicas **D4Sign**. O projeto foi construído utilizando **Python**, **Playwright** (para interação com a web) e **Behave** (para escrita de cenários em linguagem natural - BDD).

## Estrutura de Funcionalidades Testadas
O robô automatiza os seguintes cenários:
1. **Upload de Documento:** Faz login, busca uma pasta, envia um PDF e adiciona um signatário.
2. **Assinatura:** Abre o documento recém-criado, clica em assinar e valida com senha.
3. **Envio em Lote:** Cria um lote, sobe uma planilha (`.xlsx`), um documento (`.pdf`) e envia para processamento.
4. **Grupo de Assinatura:** Cria um grupo no painel e adiciona um signatário a ele.

---

## Pré-requisitos e Instalação

Antes de iniciar os testes crie um cofre na conta desejada chamado "playwright"

Antes de rodar, certifique-se de ter o **Python** instalado na sua máquina. Em seguida, instale as bibliotecas necessárias abrindo o terminal na pasta do projeto e rodando os comandos abaixo:

```bash
# 1. Instalar as bibliotecas do projeto
pip install behave playwright python-dotenv

# 2. Baixar os navegadores do Playwright
playwright install
