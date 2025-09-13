def adicionar_tarefa (minhas_tarefas, tarefa):
    minhas_tarefas.append(tarefa)
    print ("Tarefa Adicionada com Sucesso!")
    return minhas_tarefas


def listar_tarefas (minhas_tarefas):
    print ('-'*50);'\n'
    print ('\n Minhas Tarefas\n')
    print ('-' * 50);'\n'
    n = 1
    for tarefa in minhas_tarefas:
        print(f'{n}-{tarefa}'); '\n'
        n += 1
        print ('¨' * 50);'\n'


def exibir_menu ():
    print ('Escolha uma opção:\n'\
           "1 - Adicionar nova tarefa\n" \
           "2 - Listar tarefas\n" \
           "3 - Excluir tarefa\n" \
           "4 - Sair")

def excluir_tarefas (minhas_tarefas,tarefa):
    minhas_tarefas.pop((tarefa-1))
    return minhas_tarefas

minhas_tarefas = []

continuar = True 
while continuar:
    exibir_menu ()
    opcao = input('O que deseja fazer? ')
    if opcao == "1" :
        tarefa = input('Insira uma nova tarefa: ')
        minhas_tarefas = adicionar_tarefa(minhas_tarefas, tarefa)
    elif opcao == "2":
        listar_tarefas(minhas_tarefas)
    elif opcao == "3":
        tarefa = input('Qual o número da tarefa a ser excluída?')
        if not tarefa.isnumeric():
            print ('Número Inválido')
        elif int (tarefa) > len (minhas_tarefas):
            print ('Número Inválido')
        elif int (tarefa)<= 0:
            print ('Número Inválido')
        else:
                excluir_tarefas (minhas_tarefas,int(tarefa))
    elif opcao == "4":
        continuar = False
    else:
        print ('Opção Inválida! Tente novamente!')
    print ('\n')

