from django.db import models


# Modelo KitFoto
class KitFotoModel(models.Model):

    nome = models.CharField(max_length=60)
    capacidade = models.IntegerField()
    preco = models.FloatField()
    espaco = models.FloatField()
    qtd = models.IntegerField()

    def __str__(self):
        return self.nome


# Modelo Eletro
class EletroModel(models.Model):

    nome = models.CharField(max_length=60)
    potencia = models.IntegerField()
    consumo = models.FloatField()

    def __str__(self):
        return self.nome


# Modelo Orcamento
class OrcamentoModel(models.Model):

    nome = models.CharField(max_length=60)
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


# Modelo ItemOrcamento
class ItemOrcamentoModel(models.Model):

    orcamento = models.ForeignKey(
        OrcamentoModel,
        on_delete=models.CASCADE
    )

    eletro = models.ForeignKey(
        EletroModel,
        on_delete=models.CASCADE
    )

    qtd = models.IntegerField()

    def __str__(self):
        return f"{self.orcamento.nome} - {self.eletro.nome}"