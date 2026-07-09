class Atividade:
    def __init__(self, titulo, nota, peso, status):
        
        if nota < 0 or nota > 10:
            raise ValueError("Nota deve estar entre 0 e 10.")
        if peso < 1:
            raise ValueError("Peso deve ser no mínimo 1.")

        self.titulo = titulo
        self.nota = nota
        self.peso = peso
        self.status = status

    def nota_ponderada(self):
        return self.nota * self.peso
    
class Estudante:
    def __init__(self, nome, matricula, iniciais):
        self.nome = nome
        self.matricula = matricula
        self.iniciais = iniciais
        self.lista_atividades = []

    def adicionar_atividade(self, atividade):
        self.lista_atividades.append(atividade)

    def calcular_media(self):
        soma_ponderadas = 0
        soma_pesos = 0
        for atividade in self.lista_atividades:
            soma_ponderadas += atividade.nota_ponderada()
            soma_pesos += atividade.peso
        return soma_ponderadas / soma_pesos

    def relatorio(self):
        print(f"\n--- Relatório de {self.nome} ---")
        print(f"Matrícula: {self.matricula}")
        print(f"Iniciais: {self.iniciais}")

        for atividade in self.lista_atividades:
            print(f"  Atividade: {atividade.titulo} | Nota: {atividade.nota} | "
                  f"Peso: {atividade.peso} | Status: {atividade.status} | "
                  f"Ponderada: {atividade.nota_ponderada():.2f}")

        media = self.calcular_media()
        print(f"Média ponderada final: {media:.2f}")

        if media >= 7:
            situacao = "Aprovado"
        elif media >= 4:
            situacao = "Recuperação"
        else:
            situacao = "Reprovado"

        print(f"Situação final: {situacao}")




estudante = Estudante("Iara Puama Lopes", "20260012539", "IPL")

estudante.adicionar_atividade(Atividade("1VA", 4.0, 2, "Concluída"))
estudante.adicionar_atividade(Atividade("Lista de exercícios", 6.5, 1, "Concluída"))
estudante.adicionar_atividade(Atividade("Trabalho em grupo", 7.0, 2, "Concluída"))
estudante.adicionar_atividade(Atividade("2VA", 7.5, 4, "Concluída"))

estudante.relatorio()