# language: pt
@lote
Funcionalidade: Envio em lote na plataforma D4Sign

  Cenário: Realizar upload de planilha e PDF para processamento
    Dado que eu estou logado na D4Sign com minhas credenciais
    E acesso a tela de envio em lote
    Quando eu preparo um novo lote com o nome "teste pw"
    E faco o upload da planilha e do documento PDF
    Entao eu envio o lote para processamento com minha senha