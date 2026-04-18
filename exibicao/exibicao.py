from formatacao.formatar_bytes import formatar_bytes
import datetime

# Exibe dados da CPU
def exibir_cpu(dados):
    print("### CPU ###")
    print("Núcleos lógicos:", dados["logicos"])
    print("Núcleos físicos:", dados["fisicos"])
    print("Uso da CPU:     ", dados["uso"], "%")

# Exibe dados da memória
def exibir_memoria(dados):
    print("\n### MEMÓRIA ###")
    print("Total:      ", formatar_bytes(dados["total"]))
    print("Em uso:     ", formatar_bytes(dados["usado"]))
    print("Disponível: ", formatar_bytes(dados["disponivel"]))
    print("Uso:        ", dados["percent"], "%")

# Exibe lista de processos
def exibir_processos(lista):
    print("\n### PROCESSOS ###")
    for proc in lista:
        print(f"PID: {proc['pid']}  |  Nome: {proc['name']}")

# Exibe detalhes de um processo
def exibir_processo_pid(dados):
    if "erro" in dados:
        print("Erro:", dados["erro"])
        return
    print("\n### DETALHES DO PROCESSO ###")
    print("Nome:    ", dados["nome"])
    print("Status:  ", dados["status"])
    print("Memória: ", formatar_bytes(dados["memoria"]))
    print("CPU:     ", dados["cpu"], "%")
    criado = datetime.datetime.fromtimestamp(dados["criado"])
    print("Criado:  ", criado.strftime("%Y-%m-%d %H:%M:%S"))

# Exibe dados de energia
def exibir_energia(dados):
    print("\n### ENERGIA ###")
    if dados is None:
        print("Bateria não disponível neste computador.")
        return
    print("Bateria:  ", dados["percent"], "%")
    print("Carregando:", "Sim" if dados["conectado"] else "Não")