##### P 39, S 30, I IPL

P = 39
I = "IPL"

nome = input("Nome: ")
matricula = input("Matrícula: ")
paginas = int(input("Quantidade de páginas: "))
tipo = input("Tipo de impressão (P - preto e branco / C - colorida): ").strip().upper()
encadernacao = input("Deseja encadernação? (S/N): ").strip().upper() 


PRECO_PB = 0.25
PRECO_COLORIDA = 0.80
PRECO_ENCADERNACAO = 8.00
PERCENTUAL_DESCONTO = 0.10
limite_desconto = 50 + (P % 20)

if tipo == "P":
    preco_pagina = PRECO_PB
elif tipo == "C":
    preco_pagina = PRECO_COLORIDA
else:
    preco_pagina = None

if preco_pagina is None:
    print("Erro: tipo de impressão inválido!")
else:
    subtotal = paginas * preco_pagina

    desconto = 0
    if paginas > limite_desconto:
        desconto = subtotal * PERCENTUAL_DESCONTO

    subtotal_com_desconto = subtotal - desconto

    valor_encadernacao = PRECO_ENCADERNACAO if encadernacao == "S" else 0

    total = subtotal_com_desconto + valor_encadernacao

    print(f"\nNome: {nome}")
    print(f"Matrícula: {matricula}")
    print(f"I: {I}")
    print(f"Subtotal das páginas: R$ {subtotal:.2f}") 
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Encadernação: R$ {valor_encadernacao:.2f}")
    print(f"Total final: R$ {total:.2f}")