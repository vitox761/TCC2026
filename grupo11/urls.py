"""
URL configuration for grupo11 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from . import views
from django.views.generic.base import RedirectView

urlpatterns = [
    path('', views.homePageView, name='home_page'),
    path('admin/', views.adminPageView, name='admin'),
    path('painel/', admin.site.urls),
    path('favicon.ico', RedirectView.as_view(url='/static/images/pet-icon.ico')),
    path('solicitar/passo1',views.solicitarOrcamentoPasso1View, name='orcamento_passo1'),
    path('solicitar/passo2/<int:orcamento_id>/',views.solicitarOrcamentoPasso2View, name='orcamento_passo2'),
    path('visualizar/eletro',views.visualizarEletroView,name='visualizar_eletrodomestico'),
    path('cadastro/eletro',views.cadastroEletroView, name='criar_eletrodomestico'),
    path('editar/eletro/<id>',views.editarEletroView, name='editar_eletrodomestico'),
    path('deletar/eletro/<id>',views.deletarEletroView, name='deletar_eletrodomestico'),
    path('visualizar/kit',views.visualizarKitView,name='visualizar_kit'),
    path('cadastro/kit',views.cadastroKitView, name='criar_kit'),
    path('editar/kit/<id>',views.editarKitView, name='editar_kit'),
    path('deletar/kit/<id>',views.deletarKitView, name='deletar_kit'),
    path('orcamento/resumo/<int:orcamento_id>/',views.orcamentoResumoView,name='orcamentoResumoView')
]

urlpatterns += [
    path('accounts/', include('django.contrib.auth.urls'))
]