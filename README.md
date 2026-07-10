# Project_Senha


# app_Senha





## 📂 Estrutura do Projeto

# Abaixo está a árvore de diretórios do projeto, estruturada seguindo o padrão MVT (Model-View-Template) do Django:

###
## PROJETO_SENHAS_INTERFACE/
### │
### ├── .venv/                         # Ambiente virtual Python (isolamento de dependências)
### │
### ├── appSenha/                      # Aplicativo responsável pela lógica de senhas
### │   ├── migrations/                # Histórico de alterações do banco de dados
### │   ├── templates/                 # Camada de Apresentação (Interface HTML)
### │   │   ├── cadastro.html          # Tela do formulário de cadastro e botões de ação
### │   │   └── lista.html             # Tela de listagem das senhas salvas
### │   ├── __init__.py
### │   ├── admin.py                   # Configuração do painel administrativo do Django
### │   ├── apps.py                    # Configurações do ecossistema do app
### │   ├── models.py                  # Camada de Dados (Mapeamento da tabela CredencialSenha)
### │   ├── tests.py                   # Testes unitários automatizados
### │   └── views.py                   # Camada de Lógica (Processamento das requisições e regras)
### │
### ├── cadastro_senhas/               # Diretório de configuração do projeto Django
### │   ├── __init__.py
### │   ├── asgi.py                    # Configuração para servidores assíncronos
### │   ├── settings.py                # Configurações globais do projeto (Bancos, Apps, Templates)
### │   ├── urls.py                    # Roteamento global de URLs do sistema
### │   └── wsgi.py                    # Configuração para implantação (Deployment) em servidores
### ├── static/                        # Pasta de arquivos estáticos globais (CSS, JS, Imagens)
### │
### │
### ├── db.sqlite3                     # Banco de dados padrão do projeto (gerado após o migrate)
### ├── Cadastros_senha.txt            # Arquivo de texto gerado para persistência física paralela
### └── manage.py                      # Utilitário de linha de comando do Django para gerenciar o projeto



# 🔐 Gerenciador de Senhas Web (Django & Python)

Este projeto foi desenvolvido com fins acadêmicos e de estudo autônomo, com o objetivo de compreender a transição de scripts procedurais em Python para aplicações web estruturadas utilizando o framework **Django 6.x**.

O sistema consiste em um gerenciador local de credenciais onde o usuário pode cadastrar, listar e excluir senhas de acesso de forma segura através de uma interface web baseada no padrão arquitetural **MVT (Model-View-Template)**.

---

## 🚀 Funcionalidades e Objetivos Pedagógicos

- **Persistência em Banco de Dados (ORM):** Substituição da manipulação de arquivos planos (`.txt`) por um banco de dados relacional robusto (SQLite), utilizando o mapeamento objeto-relacional do Django para operações de Create, Read e Delete (CRUD).
- **Geração Dinâmica de Relatórios:** Criação de uma rotina no backend para ler o banco de dados em tempo real e gerar um arquivo físico de texto (`Cadastros_senha.txt`) sob demanda para download, evitando concorrência de arquivos no servidor.
- **Exclusão Dinâmica com Parâmetros de URL:** Implementação de rotas dinâmicas capturando chaves primárias (IDs) para a remoção segura de registros através da interface visual.
- **Portabilidade com PyInstaller:** Empacotamento de todo o ecossistema do Django e interpretador Python em uma bolha de runtime isolada (`.exe`), permitindo a execução nativa do sistema em ambiente Windows sem necessidade de dependências pré-instaladas.

---

## 📂 Arquivos Desenvolvidos Especificamente no Projeto

```text
PROJETO_app_senha/
│
├── app_Senha/
│   ├── templates/
│   │   ├── cadastro.html   # Interface com o formulário de cadastro e botões de ação
│   │   └── lista.html      # Página que exibe a tabela com as senhas e ação de exclusão
│   │
│   ├── models.py           # Definição da tabela 'CredencialSenha' (Camada de Dados)
│   └── views.py            # Lógica de negócio (Salvar, excluir e geração dinâmica de txt)
│
├── cadastro_senhas/
│   ├── settings.py         # Registro de apps e mapeamento do BASE_DIR para templates/static
│   └── urls.py             # Definição das rotas e parâmetros dinâmicos de navegação
│
├── run.py                  # Script auxiliar para inicialização automatizada do servidor no executável
└── README.md               # Documentação do projeto