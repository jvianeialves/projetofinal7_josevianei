from alunos_disciplinas import alunos, disciplinas

def exibir_menu():
    print("\n===Menu de Alunos IFCE=====")
    print("1 - Listar alunos (resumido)")
    print("2 - Cadastrar novo aluno")
    print("3 - Listar disciplinas (resumido)")
    print("4 - Cadastrar nova disciplina")
    print("5 - Matricular aluno em disciplina")
    print("6 - Lançar nota")
    print("7 - Listar todos os alunos (detalhado)")
    print("8 - Listar todas as disciplinas (detalhado)")
    print("9 - Exibir boletim de um aluno")
    print("10 - Sair")

def listar_alunos():
    print("\n--- Lista de Alunos ---")
    for matricula, dados in alunos.items():
        print(f"{matricula} - {dados['nome']}")

def cadastrar_aluno():
    print("\n--- Cadastro de Novo Aluno ---")
    matricula = input("Digite a matrícula: ").strip()
    if matricula in alunos:
        print("Matrícula já cadastrada!")
        return
    
    nome = input("Digite o nome do aluno: ").strip()
    alunos[matricula] = {"nome": nome, "disciplinas": set(), "notas": {}}
    print(f"Aluno {nome} cadastrado com sucesso!")

def listar_disciplinas():
    print("\n--- Lista de Disciplinas ---")
    for codigo, dados in disciplinas.items():
        print(f"{codigo} - {dados['nome']}")

def cadastrar_disciplina():
    print("\n--- Cadastro de Nova Disciplina ---")
    codigo = input("Digite o código da disciplina (ex: D11): ").strip()
    if codigo in disciplinas:
        print("Atenção!!! Código já cadastrado!")
        return
    
    nome = input("Digite o nome da disciplina: ").strip()
    disciplinas[codigo] = {"nome": nome, "alunos": set()}
    print(f"Disciplina {nome} cadastrada com sucesso!")

def matricular_aluno_em_disciplina():
    print("\n--- Matrícula de Aluno em Disciplina ---")
    matricula = input("Digite a matrícula do aluno: ").strip()
    if matricula not in alunos:
        print("Aluno não encontrado!")
        return
    
    listar_disciplinas()
    codigo = input("Digite o código da disciplina: ").strip()
    if codigo not in disciplinas:
        print("Atenção!!! Disciplina não encontrada!")
        return
    
    # Aqui foi para impedir matricula duplicada
    if codigo in alunos[matricula]["disciplinas"]:
        print(f"O aluno {alunos[matricula]['nome']} já está matriculado em {disciplinas[codigo]['nome']}!")
        return
    
    alunos[matricula]["disciplinas"].add(codigo)
    disciplinas[codigo]["alunos"].add(matricula)
    print(f" Aluno {alunos[matricula]['nome']} matriculado em {disciplinas[codigo]['nome']} com sucesso!")

def lancar_nota():
    print("\n--- Lançamento de Nota ---")
    matricula = input("Digite a matrícula do aluno: ").strip()
    if matricula not in alunos:
        print("Atenção!!! Aluno não encontrado!")
        return
    
    aluno = alunos[matricula]
    if not aluno["disciplinas"]:
        print("tenção!!! Aluno não está matriculado em nenhuma disciplina!")
        return
    
    print(f"Disciplinas de {aluno['nome']}:")
    for d in aluno["disciplinas"]:
        print(f"{d} - {disciplinas[d]['nome']}")
    
    codigo = input("Digite o código da disciplina: ").strip()
    if codigo not in aluno["disciplinas"]:
        print("Aluno não está matriculado nesta disciplina!")
        return
    
    try:
        nota = float(input("Digite a nota: ").strip())
    except ValueError:
        print("Nota inválida!")
        return
    
    aluno["notas"].setdefault(codigo, []).append(nota)
    print(f" Nota {nota} lançada para {aluno['nome']} em {disciplinas[codigo]['nome']}")

def listar_todos_alunos():
    print("\n--- Detalhes de Todos os Alunos ---")
    for matricula, dados in alunos.items():
        print(f"\nMatrícula: {matricula}")
        print(f"Nome: {dados['nome']}")
        if dados["disciplinas"]:
            print("Disciplinas:")
            for d in dados["disciplinas"]:
                notas = dados["notas"].get(d, [])
                media = round(sum(notas)/len(notas), 2) if notas else "Sem notas"
                status = "Aprovado" if isinstance(media, (int, float)) and media >= 6.0 else ("Reprovado" if isinstance(media, (int, float)) else "Sem notas")
                print(f" - {d} {disciplinas[d]['nome']} | Notas: {notas if notas else 'Nenhuma'} | Média: {media} | Status: {status}")
        else:
            print("Nenhuma disciplina cadastrada.")

def listar_todas_disciplinas():
    print("\n--- Detalhes de Todas as Disciplinas ---")
    for codigo, dados in disciplinas.items():
        print(f"\nCódigo: {codigo}")
        print(f"Nome: {dados['nome']}")
        if dados["alunos"]:
            print("Alunos matriculados:")
            for m in dados["alunos"]:
                print(f" - {m} {alunos[m]['nome']}")
        else:
            print("Nenhum aluno matriculado.")

def exibir_boletim():
    print("\n--- Boletim do Aluno ---")
    matricula = input("Digite a matrícula do aluno: ").strip()
    if matricula not in alunos:
        print(" Aluno não encontrado!")
        return
    
    aluno = alunos[matricula]
    print(f"\n Boletim de {aluno['nome']} (Matrícula {matricula}):")
    
    if not aluno["disciplinas"]:
        print("Aluno não está matriculado em nenhuma disciplina.")
        return
    
    soma_medias = 0
    qtd_disciplinas_com_notas = 0
    
    for d in aluno["disciplinas"]:
        nome_disc = disciplinas[d]['nome']
        notas = aluno["notas"].get(d, [])
        media = round(sum(notas)/len(notas), 2) if notas else "Sem notas"
        status = "Aprovado" if isinstance(media, (int, float)) and media >= 6.0 else ("Reprovado" if isinstance(media, (int, float)) else "Sem notas")
        print(f" - {d} {nome_disc} | Notas: {notas if notas else 'Nenhuma'} | Média: {media} | Status: {status}")
        
        # Somar apenas se houver notas
        if isinstance(media, (int, float)):
            soma_medias += media
            qtd_disciplinas_com_notas += 1
    
    # Aqui foram feitas a média geral do aluno
    if qtd_disciplinas_com_notas > 0:
        media_geral = round(soma_medias / qtd_disciplinas_com_notas, 2)
        print(f"\n Média Geral do Aluno: {media_geral}")
    else:
        print("\n Média Geral do Aluno: Sem notas registradas")

# laco  principal onde as condicoes sao verdadeiras ate chegar no breeak
while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        listar_alunos()
    elif opcao == "2":
        cadastrar_aluno()
    elif opcao == "3":
        listar_disciplinas()
    elif opcao == "4":
        cadastrar_disciplina()
    elif opcao == "5":
        matricular_aluno_em_disciplina()
    elif opcao == "6":
        lancar_nota()
    elif opcao == "7":
        listar_todos_alunos()
    elif opcao == "8":
        listar_todas_disciplinas()
    elif opcao == "9":
        exibir_boletim()
    elif opcao == "10":
        print("Encerrando o sistema...")
        break
    else:
        print("Atenção!!! Opção inválida! Tente novamente.")