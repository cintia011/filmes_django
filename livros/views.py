from django.shortcuts import render, redirect
from .models import Livro
from .forms import LivroForm

def cadastrar_livro(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_livros')
    else:
        form = LivroForm()
    return render(request, 'livros/cadastrar.html', {'form': form})

def listar_livros(request):
    livros = Livro.objects.all()
    return render(request, 'livros/listar.html', {'livros': livros})
