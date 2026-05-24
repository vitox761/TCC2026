from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .models import (
    KitFotoModel,
    EletroModel,
    OrcamentoModel,
    ItemOrcamentoModel
)
from .forms import (
    KitFotoForm,
    EletroForm,
    OrcamentoForm,
    ItemOrcamentoForm
)

def homePageView(request):
    context ={}
         
    return render(request, "homepage.html")

def adminPageView(request):
    context ={}
         
    return render(request, "admin.html")

def visualizarEletroView(request):
    eletro_list = EletroModel.objects.all().order_by('id')  # '-' para ordem decrescente
    paginator = Paginator(eletro_list, 10)
    
    page_number = request.GET.get('page')
    eletros = paginator.get_page(page_number)
    
    return render(request, 'eletro_visualizar.html', {
        'form_item': EletroForm(),
        'eletros': eletros
    })

def cadastroEletroView(request):
    context ={}
 
    form = EletroForm(request.POST or None)
    if form.is_valid():
        form.save()
    else:
        print(form.errors) 

    context['form']= form
    if request.method == 'POST':
        return render(request,'eletro_sucesso.html',context)
    else:
        return render(request, "eletro_cadastro.html", context)


def visualizarKitView(request):
    kit_list = KitFotoModel.objects.all().order_by('id')  # '-' para ordem decrescente
    paginator = Paginator(kit_list, 10)
    
    page_number = request.GET.get('page')
    kits = paginator.get_page(page_number)
    
    return render(request, 'kit_visualizar.html', {
        'form_item': KitFotoForm(),
        'kits': kits
    })

def cadastroKitView(request):
    context ={}
 
    form = KitFotoForm(request.POST or None)
    if form.is_valid():
        form.save()
    else:
        print(form.errors) 

    context['form']= form
    if request.method == 'POST':
        return render(request,'kit_sucesso.html',context)
    else:
        return render(request, "kit_cadastro.html", context)

def editarEletroView(request,id):
    instance = EletroModel.objects.get(id=id)
    form = EletroForm(instance=instance)
    context = {'form': form, 'instance': instance}

    if request.method == 'POST':
        form = EletroForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return render(request,'eletro_sucesso_editar.html',context)
    else:
        return render(request, 'eletro_editar.html', context)



def deletarEletroView(request,id):
    instance = EletroModel.objects.get(id=id)
    form = EletroForm(instance=instance)
    context = {'form': form, 'instance': instance}
    EletroModel.objects.filter(id=id).delete()

    return render(request, 'eletro_deletar.html',context)

def editarKitView(request,id):
    instance = KitFotoModel.objects.get(id=id)
    form = KitFotoForm(instance=instance)
    context = {'form': form, 'instance': instance}

    if request.method == 'POST':
        form = KitFotoForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return render(request,'kit_sucesso_editar.html',context)
    else:
        return render(request, 'kit_editar.html', context)



def deletarKitView(request,id):
    instance = KitFotoModel.objects.get(id=id)
    form = KitFotoForm(instance=instance)
    context = {'form': form, 'instance': instance}
    KitFotoModel.objects.filter(id=id).delete()

    return render(request, 'kit_deletar.html',context)


def solicitarOrcamentoPasso1View(request):
    context ={}
 
    form = OrcamentoForm(request.POST or None)
    if form.is_valid():
        orcamento = form.save()
        # redireciona para passo 2
        return redirect(
            'orcamento_passo2',
            orcamento_id=orcamento.id
        )
    else:
        print(form.errors)
         
    context['form']= form
    if request.method == 'POST':
        return render(request,'passo1_cadastro.html',context)
    else:
        return render(request, "passo1_cadastro.html", context)

def solicitarOrcamentoPasso2View(request,orcamento_id):
    context ={}
    # BUSCA O ORÇAMENTO
    orcamento = get_object_or_404(
        OrcamentoModel,
        id=orcamento_id
    )
    form = ItemOrcamentoForm(request.POST or None)
    if form.is_valid():
        item = form.save(commit=False)
        item.orcamento_id = orcamento_id
        item.save()
        # BOTÃO ADICIONAR MAIS
        if 'adicionar' in request.POST:

            return redirect(
                'orcamento_passo2',
                orcamento_id=orcamento.id
            )

        # BOTÃO FINALIZAR
        if 'finalizar' in request.POST:

            return redirect(
                'orcamentoResumoView',
                orcamento_id=orcamento.id
            )

    else:
        print(form.errors)
         
    context['form']= form
    if request.method == 'POST':
        return render(request,'passo2_cadastro.html',context)
    else:
        return render(request, "passo2_cadastro.html", context)


def orcamentoResumoView(request, orcamento_id):

    # busca orçamento
    orcamento = get_object_or_404(
        OrcamentoModel,
        id=orcamento_id
    )

    # busca itens
    itens = ItemOrcamentoModel.objects.filter(
        orcamento=orcamento
    )

    total_itens = 0
    total_consumo = 0

    for item in itens:

        total_itens += item.qtd

        total_consumo += (
            item.eletro.consumo * item.qtd
        )

    # =========================
    # SUGESTÃO DE KITS
    # =========================

    # kit abaixo do consumo
    kit_abaixo = KitFotoModel.objects.filter(
        capacidade__lt=total_consumo
    ).order_by('-capacidade').first()

    # kit ideal (acima mais próximo)
    kit_ideal = KitFotoModel.objects.filter(
        capacidade__gte=total_consumo
    ).order_by('capacidade').first()

    # kit maior
    kit_maior = KitFotoModel.objects.filter(
        capacidade__gt=total_consumo * 1.3
    ).order_by('capacidade').first()

    context = {
        'orcamento': orcamento,
        'itens': itens,
        'total_itens': total_itens,
        'total_consumo': total_consumo,

        'kit_abaixo': kit_abaixo,
        'kit_ideal': kit_ideal,
        'kit_maior': kit_maior,
    }

    return render(
        request,
        'orcamento_resumo.html',
        context
    )