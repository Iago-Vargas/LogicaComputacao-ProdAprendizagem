"""Regras de negocio usadas na triagem dos candidatos.

Neste arquivo deixei concentrada a parte principal do trabalho: as regras logicas.
A view do Django apenas mostra os dados na tela, enquanto este modulo decide quais
candidatos passam em cada desafio.
"""

from .data import CANDIDATOS

IDADE_MINIMA_MAIORIDADE = 18
IDADE_MAXIMA_POTENCIAL_JOVEM = 25
EXPERIENCIA_MINIMA_INTERNACIONAL = 3
EXPERIENCIA_MINIMA_QUALIFICACAO = 1
EXPERIENCIA_MINIMA_SENIOR = 5

CATEGORIA_SENIOR = "SÊNIOR"
CATEGORIA_JUNIOR = "JÚNIOR"


def desafio_1(candidatos=CANDIDATOS):
    """Seleciona quem tem maioridade legal E curso tecnico completo."""
    return [
        candidato
        for candidato in candidatos
        if candidato["idade"] >= IDADE_MINIMA_MAIORIDADE and candidato["tecnico"]
    ]


def desafio_2(candidatos=CANDIDATOS):
    """Seleciona quem tem experiencia minima OU dominio de ingles."""
    return [
        candidato
        for candidato in candidatos
        if candidato["experiencia"] >= EXPERIENCIA_MINIMA_INTERNACIONAL
        or candidato["ingles"]
    ]


def desafio_3(candidatos=CANDIDATOS):
    """Seleciona jovens com pelo menos uma qualificacao.

    Os parenteses sao importantes aqui: primeiro verifico se a pessoa e jovem,
    depois confirmo se ela possui curso tecnico OU alguma experiencia.
    """
    return [
        candidato
        for candidato in candidatos
        if candidato["idade"] < IDADE_MAXIMA_POTENCIAL_JOVEM
        and (
            candidato["tecnico"]
            or candidato["experiencia"] >= EXPERIENCIA_MINIMA_QUALIFICACAO
        )
    ]


def desafio_4(candidatos=CANDIDATOS):
    """Classifica cada candidato como senior ou junior usando uma condicional."""
    return [
        {
            **candidato,
            "categoria": (
                CATEGORIA_SENIOR
                if candidato["experiencia"] > EXPERIENCIA_MINIMA_SENIOR
                else CATEGORIA_JUNIOR
            ),
        }
        for candidato in candidatos
    ]


def montar_desafios(candidatos=CANDIDATOS):
    """Monta os dados que o template precisa para renderizar os desafios."""
    return [
        {
            "numero": 1,
            "titulo": "Triagem de Qualificação Técnica",
            "operador": "Operador E",
            "regra": "Idade maior ou igual a 18 E curso técnico completo.",
            "expressao": "idade >= 18 and tecnico",
            "resultados": desafio_1(candidatos),
        },
        {
            "numero": 2,
            "titulo": "Expansão de Talentos Internacionais",
            "operador": "Operador OU",
            "regra": "Experiência mínima de 3 anos OU domínio da língua inglesa.",
            "expressao": "experiencia >= 3 or ingles",
            "resultados": desafio_2(candidatos),
        },
        {
            "numero": 3,
            "titulo": "Filtro de Potencial Jovem",
            "operador": "Lógica combinada",
            "regra": (
                "Menos de 25 anos E alguma qualificação: "
                "técnico OU experiência mínima de 1 ano."
            ),
            "expressao": "idade < 25 and (tecnico or experiencia >= 1)",
            "resultados": desafio_3(candidatos),
        },
    ]
