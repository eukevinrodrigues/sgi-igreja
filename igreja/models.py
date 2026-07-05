from django.db import models

class ConfiguracaoIgreja(models.Model):
    nome_igreja = models.CharField(max_length=200, default="Assembleia de Deus - Ministério Mucuri")
    endereco = models.CharField(max_length=255, default="RUA EMILIO CHAGAS, 342, VILA INDEPENDENCIA, CARIACIA - ES.")
    email = models.EmailField(blank=True)
    cnpj = models.CharField(max_length=30, blank=True)
    pastor_presidente = models.CharField(max_length=150, blank=True)
    vice_presidente = models.CharField(max_length=150, blank=True)
    logo = models.ImageField(upload_to="logos/", blank=True, null=True)
    assinatura_pastor = models.ImageField(upload_to="assinaturas/", blank=True, null=True)

    def __str__(self):
        return self.nome_igreja

class Membro(models.Model):
    numero_registro = models.CharField(max_length=30, unique=True)
    nome = models.CharField(max_length=200)
    sexo = models.CharField(max_length=20, blank=True)
    nascimento = models.DateField(blank=True, null=True)
    naturalidade = models.CharField(max_length=100, blank=True)
    cep = models.CharField(max_length=20, blank=True)
    rua = models.CharField(max_length=200, blank=True)
    numero = models.CharField(max_length=20, blank=True)
    bairro = models.CharField(max_length=100, blank=True)
    cidade = models.CharField(max_length=100, blank=True)
    rg = models.CharField(max_length=50, blank=True)
    cpf = models.CharField(max_length=30, blank=True)
    telefone = models.CharField(max_length=30, blank=True)
    nome_mae = models.CharField(max_length=200, blank=True)
    nome_pai = models.CharField(max_length=200, blank=True)
    estado_civil = models.CharField(max_length=50, blank=True)
    conjuge = models.CharField(max_length=200, blank=True)
    data_casamento = models.DateField(blank=True, null=True)
    igreja = models.CharField(max_length=200, blank=True)
    cargo = models.CharField(max_length=100, blank=True)
    sede = models.CharField(max_length=150, blank=True)
    situacao = models.CharField(max_length=50, default="Ativo")
    recebido_por = models.CharField(max_length=150, blank=True)
    denominacao = models.CharField(max_length=150, blank=True)
    data_recebimento = models.DateField(blank=True, null=True)
    quem_consagrou = models.CharField(max_length=150, blank=True)
    data_consagracao = models.DateField(blank=True, null=True)
    batismo_igreja = models.CharField(max_length=150, blank=True)
    batismo_cidade = models.CharField(max_length=100, blank=True)
    batismo_data = models.DateField(blank=True, null=True)
    batismo_espirito = models.CharField(max_length=10, blank=True)
    local_batismo_espirito = models.CharField(max_length=150, blank=True)
    data_batismo_espirito = models.DateField(blank=True, null=True)
    foto = models.ImageField(upload_to="fotos/", blank=True, null=True)
    observacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome

class Evento(models.Model):
    data = models.DateField()
    descricao = models.CharField(max_length=255)

    class Meta:
        ordering = ["data"]

    def __str__(self):
        return f"{self.data} - {self.descricao}"
