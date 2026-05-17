from django.core.management.base import BaseCommand

from triagem.services import desafio_1, desafio_2, desafio_3, desafio_4


class Command(BaseCommand):
    help = "Exibe no console os resultados dos desafios do produto de aprendizagem."

    def handle(self, *args, **options):
        """Ponto de entrada do comando `python manage.py mostrar_resultados`."""
        desafios_com_aprovados = [
            ("Desafio 1 - Triagem de Qualificação Técnica", desafio_1()),
            ("Desafio 2 - Expansão de Talentos Internacionais", desafio_2()),
            ("Desafio 3 - Filtro de Potencial Jovem", desafio_3()),
        ]

        for titulo, candidatos in desafios_com_aprovados:
            self._mostrar_candidatos_aprovados(titulo, candidatos)

        self._mostrar_classificacao_salarial()

    def _mostrar_candidatos_aprovados(self, titulo, candidatos):
        # Esta saida segue exatamente a ideia do PDF: mostrar ID e Nome dos
        # candidatos aprovados em cada desafio.
        self.stdout.write(f"\n{titulo}")
        for candidato in candidatos:
            self.stdout.write(f"ID: {candidato['id']} | Nome: {candidato['nome']}")

    def _mostrar_classificacao_salarial(self):
        # No quarto desafio todos aparecem, mas agora rotulados como senior/junior.
        self.stdout.write("\nDesafio 4 - Classificação Salarial")
        for candidato in desafio_4():
            self.stdout.write(
                f"Nome: {candidato['nome']} | Categoria: {candidato['categoria']}"
            )
