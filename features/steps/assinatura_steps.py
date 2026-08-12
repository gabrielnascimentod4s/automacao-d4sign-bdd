from behave import given, when, then
import os
from datetime import datetime

@given('acesso o link do documento recem criado')
def step_acessa_link_salvo(context):
    link = context.browser.link_do_documento
    context.page.goto(link)
    context.page.wait_for_timeout(3000)

@when('eu inicio o processo de assinatura')
def step_inicia_assinatura(context):
    # pop-up
    context.page.wait_for_timeout(1000)
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    
    botao_assinar = context.page.get_by_role("button", name="Assinar", description="Assinar")
    botao_assinar.wait_for(state="visible")
    botao_assinar.click()
    
    context.page.wait_for_timeout(2000)

@then('eu confirmo a assinatura com minha senha')
def step_confirma_assinatura(context):
    senha = os.getenv("D4SIGN_SENHA")
    
    # Preenche a senha
    campo_senha = context.page.get_by_role("textbox", name="Senha da conta")
    campo_senha.wait_for(state="visible")
    campo_senha.fill(senha)
    
    # Clica em concordar
    context.page.get_by_role("button", name="Estou De Acordo - Assinar").click()
    
    # Pausa de 5 segundos 
    context.page.wait_for_timeout(5000)
    
    # Tira o print do sucesso
    os.makedirs("evidencias", exist_ok=True)
    agora = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"evidencias/sucesso_assinatura_{agora}.png"
    
    context.page.screenshot(path=nome_arquivo, full_page=True)
    print("Sucesso! O documento foi assinado.")