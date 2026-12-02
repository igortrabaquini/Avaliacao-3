"""Views HTML e API. A API usa JsonResponse explicitamente, sem serializers."""
import json

from django.http import JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import ensure_csrf_cookie

from .models import Filme


@ensure_csrf_cookie
def pagina_inicial(request):
    """Entrega a página e garante que o cookie csrftoken seja criado."""
    return render(request, "filmes/index.html")


def filme_para_dict(filme):
    """Converte um objeto Filme em um dicionário serializável como JSON."""
    return {
        "id": filme.id,
        "titulo": filme.titulo,
        "genero": filme.genero,
        "ano": filme.ano,
        "assistido": filme.assistido,
    }


def ler_json(request):
    """Lê o corpo JSON e transforma erros de sintaxe em uma resposta controlada."""
    try:
        dados = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, JsonResponse({"erro": "Corpo da requisição deve conter JSON válido"}, status=400)

    if not isinstance(dados, dict):
        return None, JsonResponse({"erro": "O JSON deve ser um objeto"}, status=400)

    return dados, None


def validar_dados(dados, parcial=False):
    """
    Valida os campos recebidos.
    No POST e PUT, título, gênero e ano são obrigatórios.
    O campo assistido é opcional e assume False quando não informado.
    """
    obrigatorios = ("titulo", "genero", "ano")
    if not parcial:
        for campo in obrigatorios:
            if campo not in dados or dados[campo] in (None, ""):
                return f"Campo '{campo}' é obrigatório"

    if "titulo" in dados:
        if not isinstance(dados["titulo"], str) or not dados["titulo"].strip():
            return "Campo 'titulo' deve ser um texto não vazio"
        if len(dados["titulo"].strip()) > 100:
            return "Campo 'titulo' deve ter no máximo 100 caracteres"

    if "genero" in dados:
        if not isinstance(dados["genero"], str) or not dados["genero"].strip():
            return "Campo 'genero' deve ser um texto não vazio"
        if len(dados["genero"].strip()) > 50:
            return "Campo 'genero' deve ter no máximo 50 caracteres"

    if "ano" in dados:
        # bool é subclasse de int em Python, por isso é rejeitado explicitamente.
        if isinstance(dados["ano"], bool) or not isinstance(dados["ano"], int):
            return "Campo 'ano' deve ser um número inteiro"

    if "assistido" in dados and not isinstance(dados["assistido"], bool):
        return "Campo 'assistido' deve ser verdadeiro ou falso"

    return None


def lista_cria_filmes(request):
    """GET lista filmes; POST cria um filme."""
    if request.method == "GET":
        filmes = Filme.objects.all().order_by("titulo")
        return JsonResponse([filme_para_dict(f) for f in filmes], safe=False)

    if request.method == "POST":
        dados, erro = ler_json(request)
        if erro:
            return erro

        mensagem = validar_dados(dados)
        if mensagem:
            return JsonResponse({"erro": mensagem}, status=400)

        filme = Filme.objects.create(
            titulo=dados["titulo"].strip(),
            genero=dados["genero"].strip(),
            ano=dados["ano"],
            assistido=dados.get("assistido", False),
        )
        return JsonResponse(filme_para_dict(filme), status=201)

    return JsonResponse({"erro": "Método não permitido"}, status=405)


def detalhe_filme(request, filme_id):
    """GET consulta; PUT atualiza; DELETE remove um filme específico."""
    try:
        filme = Filme.objects.get(pk=filme_id)
    except Filme.DoesNotExist:
        return JsonResponse({"erro": "Filme não encontrado"}, status=404)

    if request.method == "GET":
        return JsonResponse(filme_para_dict(filme))

    if request.method == "PUT":
        dados, erro = ler_json(request)
        if erro:
            return erro

        mensagem = validar_dados(dados)
        if mensagem:
            return JsonResponse({"erro": mensagem}, status=400)

        filme.titulo = dados["titulo"].strip()
        filme.genero = dados["genero"].strip()
        filme.ano = dados["ano"]
        filme.assistido = dados.get("assistido", filme.assistido)
        filme.save()
        return JsonResponse(filme_para_dict(filme))

    if request.method == "DELETE":
        filme.delete()
        # 204 significa sucesso sem corpo de resposta.
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido"}, status=405)
