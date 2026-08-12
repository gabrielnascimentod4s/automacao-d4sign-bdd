# language: pt
@upload
Funcionalidade: Criar Documento no Cofre

  Cenário: Fazer upload do documento e enviar para assinatura
    Dado que eu estou logado na D4Sign com minhas credenciais
    Quando eu busco a pasta "PLAYWRIGHT" e faco o upload do documento
    E adiciono meu email como signatario e envio para assinatura
    Entao o documento e gerado e eu guardo o link dele