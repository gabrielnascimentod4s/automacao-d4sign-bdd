# language: pt
@grupo
Funcionalidade: Gestão de Grupos de Assinatura

  Cenário: Criar um novo grupo e adicionar um signatário
    Dado que eu estou logado na D4Sign com minhas credenciais
    E acesso a tela de grupos de assinatura
    Quando eu crio um novo grupo com o nome "Teste playwright"
    E adiciono meu email como signatario a este grupo
    Entao o grupo e configurado com sucesso