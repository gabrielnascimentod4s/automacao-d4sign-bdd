from playwright.sync_api import sync_playwright
import os
from dotenv import load_dotenv

def before_all(context):
    # Carrega as variáveis do arquivo .env
    load_dotenv()
    
    context.playwright = sync_playwright().start()
    # Mantendo visível (False)
    context.browser = context.playwright.chromium.launch(headless=False)

def before_scenario(context, scenario):
    context.page = context.browser.new_page()

def after_scenario(context, scenario):
    context.page.close()

def after_all(context):
    context.browser.close()
    context.playwright.stop()