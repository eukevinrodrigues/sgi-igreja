from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ConfiguracaoIgrejaForm, EventoForm, MembroForm
from .models import ConfiguracaoIgreja, Evento, Membro

@login_required
def dashboard(request):
    return render(request, "dashboard.html", {
        "total_membros": Membro.objects.count(),
        "membros_ativos": Membro.objects.filter(situacao__icontains="Ativo").count(),
        "total_eventos": Evento.objects.count(),
        "ultimos_membros": Membro.objects.order_by("-criado_em")[:5],
    })

@login_required
def configuracoes(request):
    config = ConfiguracaoIgreja.objects.first()
    if not config:
        config = ConfiguracaoIgreja.objects.create()
    if request.method == "POST":
        form = ConfiguracaoIgrejaForm(request.POST, request.FILES, instance=config)
        if form.is_valid():
            form.save()
            messages.success(request, "Configurações salvas com sucesso.")
            return redirect("configuracoes")
    else:
        form = ConfiguracaoIgrejaForm(instance=config)
    return render(request, "igreja/configuracoes.html", {"form": form})

@login_required
def membro_lista(request):
    busca = request.GET.get("q", "")
    membros = Membro.objects.all()
    if busca:
        membros = membros.filter(
            Q(nome__icontains=busca) | Q(cpf__icontains=busca) |
            Q(numero_registro__icontains=busca) | Q(cargo__icontains=busca) |
            Q(sede__icontains=busca)
        )
    return render(request, "igreja/membro_lista.html", {"membros": membros, "busca": busca})

@login_required
def membro_criar(request):
    form = MembroForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Membro cadastrado com sucesso.")
        return redirect("membro_lista")
    return render(request, "igreja/membro_form.html", {"form": form, "titulo": "Novo Membro"})

@login_required
def membro_detalhe(request, pk):
    return render(request, "igreja/membro_detalhe.html", {"membro": get_object_or_404(Membro, pk=pk)})

@login_required
def membro_editar(request, pk):
    membro = get_object_or_404(Membro, pk=pk)
    form = MembroForm(request.POST or None, request.FILES or None, instance=membro)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Membro atualizado com sucesso.")
        return redirect("membro_detalhe", pk=membro.pk)
    return render(request, "igreja/membro_form.html", {"form": form, "titulo": "Editar Membro"})

@login_required
def membro_excluir(request, pk):
    membro = get_object_or_404(Membro, pk=pk)
    if request.method == "POST":
        membro.delete()
        messages.success(request, "Membro excluído com sucesso.")
        return redirect("membro_lista")
    return render(request, "igreja/confirmar_exclusao.html", {"objeto": membro})

@login_required
def evento_lista(request):
    return render(request, "igreja/evento_lista.html", {"eventos": Evento.objects.all()})

@login_required
def evento_criar(request):
    form = EventoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Evento cadastrado com sucesso.")
        return redirect("evento_lista")
    return render(request, "igreja/evento_form.html", {"form": form})
