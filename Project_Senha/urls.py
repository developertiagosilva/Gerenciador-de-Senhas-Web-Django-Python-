# from django.contrib import admin
from django.urls import path
from app_Senha import views


urlpatterns = [
    # path("admin/", admin.site.urls),
    path("", views.cadastro_home, name="cadastro_home"),
    path("baixar-arquivo/", views.abrir_arquivo_txt, name="abrir_arquivo_txt"),
    path("lista-senha/", views.listar_senhas, name="listar_senhas"),

    # NOVA ROTA: O <int:id_senha> indica que a URL aceita um número inteiro dinâmico
    path('excluir-senha/<int:id_senha>/', views.excluir_senha, name='excluir_senha'),
]
