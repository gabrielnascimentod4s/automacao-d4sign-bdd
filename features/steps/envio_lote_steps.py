from behave import given, when, then
import os
from datetime import datetime

@given('que eu estou logado na D4Sign com minhas credenciais')
def step_login(context):
    usuario = os.getenv("D4SIGN_EMAIL")
    senha = os.getenv("D4SIGN_SENHA")

    context.page.goto("https://secure.d4sign.com.br/login.html?r=/?")
    
    campo_email = context.page.locator("#Email")
    campo_email.wait_for(state="visible")
    campo_email.fill(usuario)
    
    context.page.locator("#Passwd").fill(senha)
    context.page.get_by_role("button", name="Entrar").click()
    
    context.page.wait_for_timeout(4000)

@given('acesso a tela de envio em lote')
def step_acessa_envio_lote(context):
    # popup na tela inicial
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    
    context.page.get_by_role("link", name="Envio em lote").click()
    context.page.goto("https://secure.d4sign.com.br/envioemlote/envioemlote")
    context.page.wait_for_load_state("domcontentloaded")
    context.page.wait_for_timeout(2000)

@when('eu preparo um novo lote com o nome "{nome_lote}"')
def step_prepara_lote(context, nome_lote):
    
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    
    btn_preparar = context.page.get_by_role("button", name="Preparar novo envio em lote")
    btn_preparar.wait_for(state="visible")
    btn_preparar.click()
    
    cofre = context.page.locator("#uuid-cofre")
    cofre.wait_for(state="visible")
    cofre.select_option("d26ceed3-ac5a-45f2-920b-1e592a75f7c8")
    
    context.page.get_by_role("textbox", name="Nome do documento").fill(nome_lote)
    context.page.get_by_role("button", name="Criar envio em lote").click()
    
    context.nome_lote = nome_lote
    context.page.wait_for_timeout(3000)

@when('faco o upload da planilha e do documento PDF')
def step_upload_arquivos(context):
    linha_do_lote = context.page.get_by_role("row").filter(has_text=context.nome_lote).first
    linha_do_lote.wait_for(state="visible")
    
    
    caminho_planilha = r"C:\Users\SEU_USUARIO\Desktop\1 signatário.xlsx"
    caminho_pdf = r"C:\Users\SEU_USUARIO\Desktop\lorem-ipsum.pdf"

    # --- UPLOAD DA PLANILHA ---
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    
    linha_do_lote.get_by_role("button").click()
    context.page.get_by_role("link", name="Adicionar planilha Excel (XLS)").click()
    
    botao_upload_xls = context.page.get_by_role("button", name="Choose File")
    botao_upload_xls.wait_for(state="visible")
    botao_upload_xls.set_input_files(caminho_planilha)
    
    context.page.wait_for_timeout(5000) 
    
    botao_close = context.page.get_by_role("button", name="Close")
    botao_close.click()
    botao_close.wait_for(state="hidden")

    # --- UPLOAD DO PDF ---
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    
    linha_do_lote.get_by_role("button").click()
    context.page.get_by_role("link", name="Adicionar documento principal").click()
    
    botao_upload_pdf = context.page.get_by_role("button", name="Choose File")
    botao_upload_pdf.wait_for(state="visible")
    botao_upload_pdf.set_input_files(caminho_pdf)
    
    context.page.wait_for_timeout(5000)
    
    botao_close = context.page.get_by_role("button", name="Close")
    botao_close.click()
    botao_close.wait_for(state="hidden")

@then('eu envio o lote para processamento com minha senha')
def step_envio_processamento(context):
    senha = os.getenv("D4SIGN_SENHA")
    
    linha_do_lote = context.page.get_by_role("row").filter(has_text=context.nome_lote).first
    
    context.page.wait_for_timeout(1500)
    context.page.mouse.click(10, 10)
    context.page.keyboard.press("Escape")
    
    linha_do_lote.get_by_role("button").click()
    
    context.page.get_by_role("link", name="Enviar para processamento").click()
    context.page.wait_for_timeout(2000)
    
    campo_senha = context.page.get_by_role("textbox", name="Senha da conta")
    campo_senha.wait_for(state="visible")
    campo_senha.fill(senha)
    
    context.page.get_by_role("button", name="Enviar para processamento").click()
    context.page.wait_for_timeout(5000) 

    os.makedirs("evidencias", exist_ok=True)
    agora = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"evidencias/sucesso_lote_{agora}.png"
    
    context.page.screenshot(path=nome_arquivo, full_page=True)
    print(f"Sucesso! O lote '{context.nome_lote}' foi enviado.")