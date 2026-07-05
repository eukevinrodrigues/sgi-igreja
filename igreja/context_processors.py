from .models import ConfiguracaoIgreja

def configuracao_igreja(request):
    return {"config_igreja": ConfiguracaoIgreja.objects.first()}
