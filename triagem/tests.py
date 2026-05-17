from django.test import SimpleTestCase

from .data import CANDIDATOS
from .services import CATEGORIA_JUNIOR, CATEGORIA_SENIOR
from .services import desafio_1, desafio_2, desafio_3, desafio_4


class RegrasDeTriagemTests(SimpleTestCase):
    """Testes simples para provar que as regras do PDF continuam corretas."""

    def test_dataset_tem_50_candidatos(self):
        self.assertEqual(len(CANDIDATOS), 50)

    def test_desafio_1_retorna_apenas_maiores_com_tecnico(self):
        aprovados = desafio_1()

        self.assertEqual(len(aprovados), 23)
        self.assertTrue(
            all(
                candidato["idade"] >= 18 and candidato["tecnico"]
                for candidato in aprovados
            )
        )

    def test_desafio_2_retorna_experientes_ou_com_ingles(self):
        aprovados = desafio_2()

        self.assertEqual(len(aprovados), 29)
        self.assertTrue(
            all(
                candidato["experiencia"] >= 3 or candidato["ingles"]
                for candidato in aprovados
            )
        )

    def test_desafio_3_retorna_jovens_com_alguma_qualificacao(self):
        aprovados = desafio_3()

        self.assertEqual(len(aprovados), 25)
        self.assertTrue(
            all(
                candidato["idade"] < 25
                and (candidato["tecnico"] or candidato["experiencia"] >= 1)
                for candidato in aprovados
            )
        )

    def test_classificacao_salarial(self):
        classificacoes = desafio_4()
        seniores = [
            candidato
            for candidato in classificacoes
            if candidato["categoria"] == CATEGORIA_SENIOR
        ]
        juniores = [
            candidato
            for candidato in classificacoes
            if candidato["categoria"] == CATEGORIA_JUNIOR
        ]

        self.assertEqual(len(seniores), 11)
        self.assertEqual(len(juniores), 39)
