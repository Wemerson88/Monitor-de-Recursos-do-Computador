import psutil

# Coleta e retorna os dados de bateria
def coletar_energia():
    bat = psutil.sensors_battery()
    if bat is None:
        return None
    return {
        "percent": bat.percent,
        "conectado": bat.power_plugged
    }