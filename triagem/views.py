from django.shortcuts import render

from .data import CANDIDATOS
from .services import desafio_4, montar_desafios


def index(request):
    """Renderiza a tela principal com os resultados dos quatro desafios."""
    # O contexto funciona como uma "mochila" de dados: tudo que colocamos aqui
    # fica disponivel para o arquivo HTML montar a pagina.
    contexto = {
        "total_candidatos": len(CANDIDATOS),
        "desafios": montar_desafios(CANDIDATOS),
        "classificacoes": desafio_4(CANDIDATOS),
        "candidatos": CANDIDATOS,
    }
    return render(request, "triagem/index.html", contexto)
