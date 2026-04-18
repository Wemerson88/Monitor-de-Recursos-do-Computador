from coleta.cpu import coletar_cpu
from coleta.info_memoria import coletar_memoria
from coleta.info_processos import coletar_processos, coletar_processo_pid
from coleta.energia import coletar_energia
from exibicao.exibicao import exibir_cpu, exibir_memoria, exibir_processos, exibir_processo_pid, exibir_energia

def exibir_menu():
    print("\n=============================")
    print("      MONITOR DO SISTEMA     ")
    print("=============================")
    print("  1 - CPU")
    print("  2 - Memória")
    print("  3 - Listar Processos")
    print("  4 - Detalhar Processo por PID")
    print("  5 - Energia / Bateria")
    print("  0 - Sair")
    print("=============================")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            exibir_cpu(coletar_cpu())

        elif opcao == "2":
            exibir_memoria(coletar_memoria())

        elif opcao == "3":
            exibir_processos(coletar_processos())

        elif opcao == "4":
            try:
                pid = int(input("Digite o PID: "))
                exibir_processo_pid(coletar_processo_pid(pid))
            except ValueError:
                print("PID inválido. Digite apenas números.")

        elif opcao == "5":
            exibir_energia(coletar_energia())

        elif opcao == "0":
            print("Encerrando o monitor...")
            break

        else:
            print("Opção inválida. Tente novamente.")

        input("\nPressione ENTER para voltar ao menu...")

if __name__ == "__main__":
    main()