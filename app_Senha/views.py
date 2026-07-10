import os
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import CredencialSenha


def cadastro_home(request):
    if request.method == 'POST':
        site = request.POST.get("site")
        login = request.POST.get("login")
        senha = request.POST.get("senha")
        comentario = request.POST.get("comentario")
    
        nova_senha = CredencialSenha.objects.create(
            site=site, login=login, senha=senha, comentario=comentario
        )

        caminho_arquivo = os.path.join(settings.BASE_DIR, "Cadastro_senha.txt")
        with open(caminho_arquivo, "a", encoding="utf-8") as file:
            file.write(f"Site: {site}\n")
            file.write(f"Login: {login}\n")
            file.write(f"Senha: {senha}\n")
            file.write(f"Comentarios:{comentario}\n")
            file.write("\n")
        
        return redirect("cadastro_home")

    return render(request, "app_Senha/cadastro.html")

def abrir_arquivo_txt(request):
    """
    View Acadêmica Otimizada: Em vez de ler um arquivo estático e desatualizado,
    esta função gera um arquivo de texto DINÂMICO em tempo real usando os dados do Banco.
    """
    # 1. Busca todas as credenciais atualizadas direto do banco de dados
    credenciais_atuais = CredencialSenha.objects.all().order_by('-data_cadastro')
    
    # 2. Monta uma string gigante com o texto exatamente no formato que você criou
    conteudo_atualizado = ""
    for credencial in credenciais_atuais:
        conteudo_atualizado += f"Site: {credencial.site}\n"
        conteudo_atualizado += f"Login: {credencial.login}\n"
        conteudo_atualizado += f"Senha: {credencial.senha}\n"
        conteudo_atualizado += f"Comentarios: {credencial.comentario or ''}\n"
        conteudo_atualizado += "\n"
    
    # 3. Envia essa string direto para o navegador como se fosse um arquivo de texto
    # Isso evita criar arquivos físicos duplicados ou arquivos .tmp no seu disco rígido!
    response = HttpResponse(conteudo_atualizado, content_type="text/plain; charset=utf-8")
    response['Content-Disposition'] = 'attachment; filename="Cadastros_senha.txt"'
    return response


def listar_senhas(request):
    todas_senhas = CredencialSenha.objects.all().order_by('-data_cadastro')
    contexto = {
        'lista_senhas':todas_senhas
    }
    return render(request,"app_Senha/lista.html", contexto)


# FUNÇÃO EXLUIR

from django.shortcuts import get_object_or_404 # Importe isso no topo do arquivo

def excluir_senha(request, id_senha):
    """
    View Acadêmica: Identifica um registro pelo ID e o remove do Banco de Dados.
    """
    # Busca a senha no banco pelo ID. Se não existir, retorna um erro 404 (Não Encontrado)
    senha_para_deletar = get_object_or_404(CredencialSenha, id=id_senha)
    
    # Remove o registro do Banco de Dados
    senha_para_deletar.delete()
    
    # Redireciona o usuário de volta para a página de listagem
    return redirect('listar_senhas')