from behave import given, when, then
import os
from datetime import datetime

@given('acesso a tela de grupos de assinatura')
def step_acessa_grupos(context):
    context.page.get_by_role("link", name="D4Sign", exact=True).click()
    context.page.get_by_role("link", name="Grupo de assinatura").click()

@when('eu crio um novo grupo com o nome "{nome_grupo}"')
def step_cria_grupo(context, nome_grupo):
    context.page.get_by_role("link", name="Novo grupo de assinatura").click()
    
    campo_nome = context.page.get_by_role("textbox", name="Nome do Grupo de Assinatura")
    campo_nome.wait_for(state="visible")
    campo_nome.fill(nome_grupo)
    
    context.page.get_by_role("button", name="Salvar").click()
    context.nome_grupo = nome_grupo
    
    context.page.wait_for_load_state("networkidle")

@when('adiciono meu email como signatario a este grupo')
def step_adiciona_signatario_grupo(context):
    # Puxa o email do arquivo .env
    email = os.getenv("D4SIGN_EMAIL")
    
    linha_do_grupo = context.page.get_by_role("row").filter(has_text=context.nome_grupo).first
    linha_do_grupo.wait_for(state="visible")
    linha_do_grupo.get_by_role("button").click()
    
    context.page.get_by_role("link", name="Lista de signatários").click()
    
    campo_email = context.page.get_by_role("textbox", name="Insira o e-mail do signatário")
    campo_email.wait_for(state="visible")
    campo_email.fill(email)
    
    context.page.get_by_role("button", name="Adicionar").click()

@then('o grupo e configurado com sucesso')
def step_grupo_sucesso(context):
    botao_close = context.page.get_by_role("button", name="Close")
    botao_close.wait_for(state="visible")
    botao_close.click()
    
    os.makedirs("evidencias", exist_ok=True)
    agora = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"evidencias/sucesso_grupo_{agora}.png"
    
    context.page.screenshot(path=nome_arquivo, full_page=True)