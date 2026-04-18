import psutil

# Retorna lista de processos em execução
def coletar_processos():
    processos = []
    for proc in psutil.process_iter(['pid', 'name']):
        processos.append(proc.info)
    return processos

# Retorna detalhes de um processo pelo PID
def coletar_processo_pid(pid):
    try:
        p = psutil.Process(pid)
        return {
            "nome": p.name(),
            "status": p.status(),
            "memoria": p.memory_info().rss,
            "cpu": p.cpu_percent(interval=1),
            "criado": p.create_time()
        }
    except psutil.NoSuchProcess:
        return {"erro": "PID não encontrado"}
    except psutil.AccessDenied:
        return {"erro": "Acesso negado"}