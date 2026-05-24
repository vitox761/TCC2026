from django import forms
from django.utils.translation import gettext_lazy as _

from .models import (
    KitFotoModel,
    EletroModel,
    OrcamentoModel,
    ItemOrcamentoModel
)


# FORM KIT FOTO
class KitFotoForm(forms.ModelForm):

    class Meta:
        model = KitFotoModel

        fields = [
            "nome",
            "capacidade",
            "preco",
            "espaco",
            "qtd",
        ]

        labels = {
            "nome": _("Nome"),
            "capacidade": _("Capacidade"),
            "preco": _("Preço"),
            "espaco": _("Espaço"),
            "qtd": _("Quantidade"),
        }


# FORM ELETRO
class EletroForm(forms.ModelForm):

    class Meta:
        model = EletroModel

        fields = [
            "nome",
            "potencia",
            "consumo",
        ]

        labels = {
            "nome": _("Nome"),
            "potencia": _("Potência"),
            "consumo": _("Consumo"),
        }


# FORM ORCAMENTO
class OrcamentoForm(forms.ModelForm):

    class Meta:
        model = OrcamentoModel

        fields = [
            "nome",
            "telefone",
        ]

        labels = {
            "nome": _("Nome"),
            "telefone": _("Telefone"),
        }


# FORM ITEM ORCAMENTO
class ItemOrcamentoForm(forms.ModelForm):

    class Meta:
        model = ItemOrcamentoModel

        fields = [
            "eletro",
            "qtd",
        ]

        labels = {
            "eletro": _("Eletrodoméstico"),
            "qtd": _("Quantidade"),
        }