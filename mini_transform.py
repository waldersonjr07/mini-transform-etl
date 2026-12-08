def limpar_notas(lista):
    notas_limpas = []
    for nota in lista:
        status_formatado = nota['status'].upper().strip()

        if nota['valor'] > 0 and status_formatado == 'PAGA':
            formatado = nota['cliente'].title().strip()
            nova_nota = {                               
                'cliente': formatado,
                'valor': nota['valor'],
                'status': status_formatado
            }
            notas_limpas.append(nova_nota)

    return notas_limpas                                       
                                                                                        

notas_brutas = [
    {"cliente": "  joão silva ", "valor": 150.50, "status": "PAGA"},
    {"cliente": "maria souza", "valor": -20.00, "status": "PAGA"},
    {"cliente": "CARLOS PEREIRA  ", "valor": 300.00, "status": "CANCELADA"},
    {"cliente": "ana costa", "valor": 450.00, "status": "paga"},
]

resultado = limpar_notas(notas_brutas)
print(resultado)