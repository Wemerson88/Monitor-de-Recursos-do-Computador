import psutil

# Coleta e retorna os dados da memória
def coletar_memoria():
    mem = psutil.virtual_memory()
    return {
        "total": mem.total,
        "usado": mem.used,
        "disponivel": mem.available,
        "percent": mem.percent
    }