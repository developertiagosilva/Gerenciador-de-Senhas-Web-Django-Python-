import os
import sys
import webbrowser
from threading import Timer
from django.core.management import execute_from_command_line

def abrir_navegador():
    """Fecha os olhos por 2 segundos e abre o navegador automaticamente na rota do projeto."""
    webbrowser.open("http://127.0.0.1:8000/")

if __name__ == "__main__":
    # Define as configurações do seu projeto Django
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Project_Senha.settings")
    
    # Inicia uma thread para abrir o navegador logo após o servidor subir
    Timer(2, abrir_navegador).start()
    
    # Executa o comando de subida do servidor de forma estática
    execute_from_command_line([sys.argv[0], "runserver", "--noreload"])