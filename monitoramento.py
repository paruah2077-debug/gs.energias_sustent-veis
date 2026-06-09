from dados_missao import obter_dados_missao
from alertas import verificar_alertas
from decisoes import executar_acao_automatica


def iniciar_monitoramento():

    dados = obter_dados_missao()

    print("\n===================================")
    print(" MONITORAMENTO DA MISSÃO ESPACIAL ")
    print("===================================")

    for modulo in dados:

        print(f"\nMódulo: {modulo['nome']}")
        print(f"Temperatura: {modulo['temperatura']}°C")
        print(f"Energia disponível: {modulo['energia']}%")
        print(f"Comunicação: {modulo['comunicacao']}")
        print(f"Status: {modulo['status']}")

        lista_alertas = verificar_alertas(modulo)

        if lista_alertas:
            print("\nALERTAS ENCONTRADOS:")

            for alerta in lista_alertas:
                print(f"{alerta}")

        acao = executar_acao_automatica(modulo)

        if acao:
            print(f"\nAÇÃO RECOMENDADA: {acao}")


if __name__ == "__main__":
    iniciar_monitoramento()
