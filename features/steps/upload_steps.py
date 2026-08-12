from behave import given, when, then
import os
from datetime import datetime
import re

@when('eu busco a pasta "{nome_pasta}" e faco o upload do documento')
def step_upload_documento(context, nome_pasta):
    context.page.get_by_role("textbox", name="Digite o nome da pasta ou").click()
    context.page.get_by_role("textbox", name="Digite o nome da pasta ou").fill(nome_pasta)
    context.page.get_by_role("textbox", name="Digite o nome da pasta ou").press("Enter")
    
    context.page.get_by_role("link", name="PLAYWRIGHT").click()
    
    # --- POP-UP ANTES DE "NOVO DOCUMENTO" ---
   # context.page.wait_for_timeout(1500)
   # context.page.mouse.click(10, 10)
   # context.page.keyboard.press("Escape")
    # ----------------------------------------------------
    
    context.page.get_by_role("button", name="Novo documento").click()
    context.page.get_by_role("link", name="Documento para assinatura").click()
    
    caminho_pdf = r"C:\Users\SEU_USUARIO\Desktop\lorem-ipsum.pdf"
    context.page.get_by_role("button", name="Choose File").set_input_files(caminho_pdf)
    
    context.page.wait_for_url(re.compile(r"viewblob"), timeout=60000)

@when('adiciono meu email como signatario e envio para assinatura')
def step_adicionar_signatario(context):
    # Puxa o e-mail do arquivo .env
    email = os.getenv("D4SIGN_EMAIL")
    
    # --- POP-UP ANTES DE "ADICIONAR SIGNATÁRIO" ---
    context.page.wait_for_timeout(1500)
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    # ----------------------------------------------------------
    
    campo_email = context.page.get_by_role("textbox", name="Insira o e-mail do signatário")
    campo_email.wait_for(state="visible")
    campo_email.fill(email)
    
    context.page.get_by_role("button", name="Adicionar", exact=True).click()
    
    botao_enviar = context.page.get_by_role("button", name="Enviar para assinatura")
    botao_enviar.wait_for(state="visible")
    botao_enviar.click()
    
    context.page.locator("#btnSalvarDocumento").click()
    context.page.wait_for_timeout(5000)

@then('o documento e gerado e eu guardo o link dele')
def step_guarda_link(context):
    context.browser.link_do_documento = context.page.url
    print(f"Link do documento salvo com sucesso: {context.browser.link_do_documento}")
    
    os.makedirs("evidencias", exist_ok=True)
    agora = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"evidencias/sucesso_upload_{agora}.png"
    
    context.page.screenshot(path=nome_arquivo, full_page=True)