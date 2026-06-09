def executar_acao_automatica(modulo):

    if modulo["temperatura"] > 80:
        return "Ativar sistema de resfriamento."

    if modulo["energia"] < 40:
        return "Reduzir consumo de energia dos equipamentos."

    if modulo["comunicacao"] != "OK":
        return "Reiniciar sistema de comunicação."

    if modulo["status"] == "Crítico":
        return "Acionar protocolo de emergência."

    return None
