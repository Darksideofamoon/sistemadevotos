
import sys

def mostrar_menu():
    print("\n=== Sistema de Votação (Python puro) ===")
    print("1. Registrar candidato")
    print("2. Listar candidatos")
    print("3. Votar")
    print("4. Mostrar resultado parcial")
    print("5. Zerar tudo")
    print("0. Sair")

def registrar_candidato(candidatos):
    nome = input("Nome do candidato (vazio para cancelar): ").strip()
    if not nome:
        print("Cadastro cancelado.")
        return
    # usa o próximo número disponível como id
    novo_id = max(candidatos.keys(), default=0) + 1
    candidatos[novo_id] = {"nome": nome, "votos": 0}
    print(f"Candidato registrado: [{novo_id}] {nome}")

def listar_candidatos(candidatos):
    if not candidatos:
        print("Nenhum candidato cadastrado.")
        return
    print("\nCandidatos:")
    for cid, info in sorted(candidatos.items()):
        print(f"[{cid}] {info['nome']} - {info['votos']} votos")

def votar(candidatos, brancos_nulos):
    if not candidatos:
        print("Cadastre candidatos antes de votar.")
        return
    print("\nVotação:")
    print("Digite o número do candidato, 'b' para branco, 'n' para nulo, ou 's' para sair.")
    while True:
        entrada = input("Seu voto: ").strip().lower()
        if entrada == "":
            print("Entrada vazia. Tente novamente.")
            continue
        if entrada == "s":
            print("Voltando ao menu.")
            break
        if entrada == "b":
            brancos_nulos["brancos"] += 1
            brancos_nulos["total"] += 1
            print("Voto em branco registrado.")
            continue
        if entrada == "n":
            brancos_nulos["nulos"] += 1
            brancos_nulos["total"] += 1
            print("Voto nulo registrado.")
            continue
        # tenta converter para inteiro (id do candidato)
        try:
            cid = int(entrada)
        except ValueError:
            print("Entrada inválida. Informe um número de candidato, 'b', 'n' ou 's'.")
            continue
        if cid in candidatos:
            candidatos[cid]["votos"] += 1
            brancos_nulos["total"] += 1
            print(f"Voto registrado para {candidatos[cid]['nome']}.")
        else:
            print("Candidato não encontrado. Verifique a lista de candidatos.")

def mostrar_resultado(candidatos, brancos_nulos):
    total = brancos_nulos["total"]
    print("\n--- Resultado Parcial ---")
    print(f"Total de votos: {total}")
    if total == 0:
        for info in candidatos.values():
            print(f"{info['nome']}: 0 votos (0.00%)")
        print("Brancos: 0 (0.00%)")
        print("Nulos: 0 (0.00%)")
        return
    ordenados = sorted(candidatos.items(), key=lambda kv: kv[1]["votos"], reverse=True)
    for cid, info in ordenados:
        pct = info["votos"] / total * 100
        print(f"[{cid}] {info['nome']}: {info['votos']} votos ({pct:.2f}%)")
    pct_b = brancos_nulos["brancos"] / total * 100
    pct_n = brancos_nulos["nulos"] / total * 100
    print(f"Brancos: {brancos_nulos['brancos']} votos ({pct_b:.2f}%)")
    print(f"Nulos: {brancos_nulos['nulos']} votos ({pct_n:.2f}%)")

def zerar_tudo():
    confirm = input("Tem certeza que deseja zerar candidatos e votos? (sim/nao): ").strip().lower()
    if confirm == "sim":
        return {}, {"brancos": 0, "nulos": 0, "total": 0}
    print("Operação cancelada.")
    return None, None

def main():
    candidatos = {}
    brancos_nulos = {"brancos": 0, "nulos": 0, "total": 0}

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            registrar_candidato(candidatos)
        elif opcao == "2":
            listar_candidatos(candidatos)
        elif opcao == "3":
            votar(candidatos, brancos_nulos)
        elif opcao == "4":
            mostrar_resultado(candidatos, brancos_nulos)
        elif opcao == "5":
            novos_c, novos_bn = zerar_tudo()
            if novos_c is not None:
                candidatos, brancos_nulos = novos_c, novos_bn
        elif opcao == "0":
            print("Saindo.")
            sys.exit(0)
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()