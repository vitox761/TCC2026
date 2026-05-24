from django.contrib import admin

from .models import (
    KitFotoModel,
    EletroModel,
    OrcamentoModel,
    ItemOrcamentoModel
)

admin.site.register(KitFotoModel)
admin.site.register(EletroModel)
admin.site.register(OrcamentoModel)
admin.site.register(ItemOrcamentoModel)