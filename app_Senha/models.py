from django.db import models


class CredencialSenha(models.Model):
    site = models.CharField(max_length=150, verbose_name="Site/Plataforma")
    login = models.CharField(max_length=150, verbose_name="Usuário/Login")
    senha = models.CharField(max_length=128, verbose_name="Senha")
    comentario = models.TextField(blank=True, null=True, verbose_name="Comentarios")
    data_cadastro = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.site} - {self.login}"
    