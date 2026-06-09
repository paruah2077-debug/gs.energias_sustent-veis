def verificar_alertas(modulo):

    alertas = []

    if modulo["temperatura"] > 80:
        alertas.append("Temperatura acima do limite seguro.")

    if modulo["energia"] < 40:
        alertas.append("Nível de energia muito baixo.")

    if modulo["comunicacao"] != "OK":
        alertas.append("Problema detectado na comunicação.")

    if modulo["status"] == "Crítico":
        alertas.append("Módulo em estado crítico.")

    return alertas
