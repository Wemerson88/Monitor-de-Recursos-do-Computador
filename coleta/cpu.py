import psutil

# Coleta e retorna os dados da CPU
def coletar_cpu():
    return {
        "logicos": psutil.cpu_count(),
        "fisicos": psutil.cpu_count(logical=False),
        "uso": psutil.cpu_percent(interval=1)
    }