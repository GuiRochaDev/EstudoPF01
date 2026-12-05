from django.http import JsonResponse
from .models import Transacao


def listar_transacoes(request):
    transacoes = Transacao.objects.all().values(
        'id',
        'descricao',
        'valor',
        'data',
        'tipo',
        'status',
        'observacao',
        'usuario_id',
        'categoria_id',
    )
    return JsonResponse(list(transacoes), safe=False)


def listar_transacoes_pendentes(request):
    transacoes = Transacao.objects.filter(status='PENDENTE').values(
        'id',
        'descricao',
        'valor',
        'data',
        'tipo',
        'status',
        'observacao',
        'usuario_id',
        'categoria_id',
    )
    return JsonResponse(list(transacoes), safe=False)