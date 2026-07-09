P = 39
I = "IPL"
matricula = input("Matrícula: ")

N = (P % 5) + 5

soma_notas = 0
soma_ponderadas = 0
soma_dificuldades = 0
qtd_abaixo_de_5 = 0

maior_nota = -1
posicao_maior_nota = -1

for i in range(N):
    print(f"\nAtividade {i + 1}:")
    nota = float(input("  Nota (0 a 10): "))
    dificuldade = int(input("  Dificuldade (1, 2 ou 3): "))
    

    nota_ponderada = nota * dificuldade

    soma_notas += nota
    soma_ponderadas += nota_ponderada
    soma_dificuldades += dificuldade

    if nota < 5:
        qtd_abaixo_de_5 += 1

    if nota > maior_nota:
        maior_nota = nota
        posicao_maior_nota = i + 1

media_simples = soma_notas / N
media_ponderada = soma_ponderadas / soma_dificuldades

if qtd_abaixo_de_5 == 0 and media_simples >= 7:
    classificacao = "Consistente"
elif qtd_abaixo_de_5 <= 2:
    classificacao = "Instável"
else:
    classificacao = "Crítico"

print("\n--- Relatório de Desempenho ---")
print(f"I: {I}")
print(f"Matrícula: {matricula}")
print(f"Quantidade de atividades (N): {N}")
print(f"Soma das notas ponderadas: {soma_ponderadas:.2f}")
print(f"Média simples das notas: {media_simples:.2f}")
print(f"Média ponderada: {media_ponderada:.2f}")
print(f"Quantidade de notas abaixo de 5: {qtd_abaixo_de_5}")
print(f"Posição da maior nota: {posicao_maior_nota}ª atividade")
print(f"Classificação: {classificacao}")