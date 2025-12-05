# ========================================== ÁRVORE BINÁRIA ==========================================
class No: # Classe Nó
 def __init__(n,valor):
  n.valor = valor #valor do nó
  n.e = None # valor à esquerda
  n.d = None # valor à direita

class AB: #Classe árvore Binária
 def __init__(a):
  a.raiz = None # Objeto Padrão

 def inserir(a,valor):  # recebe a raiz inicial (objeto.raiz)
  if a.raiz == None: #se a.raiz for nulo
   a.raiz = No(valor) # transforma a.raiz em um objeto de classe No
  else:
   if valor < a.raiz.valor: # se o valor inserido for menor que o a.raiz.valor 
    if a.raiz.e == None: # se o valor a esquerda estiver vazio
     a.raiz.e = No(valor) # o valor a esquerda se torna um novo objeto com o valor inserido como seu n.valor
    else:
     a.insert2(a.raiz.e,valor) # caso contrário movemos para o insert 2
     
   else: # nessa caso o valor >= a.raiz.valor: 
    if a.raiz.d == None: # e o valor a direita estiver vazio
     a.raiz.d = No(valor)# o valor a direita se torna um novo objeto com o valor inserido como seu n.valor
    else:
     a.insert2(a.raiz.d,valor)  # caso contrário movemos para o insert 2
    
    

 def insert2(a,raiz,valor):
  if valor < raiz.valor: # se o valor inserido for menor que o a.raiz.valor 
   if raiz.e == None: # se o valor a esquerda estiver vazio
    raiz.e = No(valor) # o valor a esquerda se torna um novo objeto com o valor inserido como seu n.valor
   else:
    a.insert2(raiz.e,valor) # caso contrário iremos chamar novamente o insert 2
     
  else: # nessa caso o valor >= a.raiz.valor: 
   if raiz.d == None: # se o valor a direita estiver vazio
    raiz.d = No(valor)# o valor a direita se torna um novo objeto com o valor inserido como seu n.valor
   else:
    a.insert2(raiz.d,valor)  # caso contrário iremos chamar novamente o insert 2
     

 def buscar(a,raiz,valor):
  buscador = raiz # transforma o a.raiz em buscador
  while True:
   if buscador == None: # se o buscador for nulo
    return False # retorna que o valor não está presente
   elif valor < buscador.valor: # Senão, se o valor buscado for menor que o valor da raiz atual
    buscador = buscador.e # transforma o buscador na raiz da esquerda
   elif valor > buscador.valor: # Senão, se o valor buscado for maior que o valor da raiz atual
    buscador = buscador.d # transforma o buscador na raiz da direita
   else:
    return True # nesse caso o valor buscado é igual ao buscador.valor vulgo a.raiz.valor

 def menor(a,raiz):  # recebe a raiz inicial ("objeto".raiz)
  buscador = raiz # buscador = objeto.raiz
  while buscador != None: # enquanto o valor de objeto.raiz não for nulo
   menor = buscador.valor # salva o valor atual
   buscador = buscador.e # vai para a ramificação à esquerda
  return menor # retorna o menor valor

 def maior(a,raiz): # recebe a raiz inicial ("objeto".raiz)
  buscador = raiz # buscador = objeto.raiz
  while buscador != None: # enquanto o valor de objeto.raiz não for nulo
   maior = buscador.valor # salva o valor atual
   buscador = buscador.d # vai para a ramificação à direita
  return maior # retorna o maior valor  

 def imprimir(a,raiz,memoria): # recebe a raiz inicial ("objeto".raiz) memória é uma cópia da raiz
  memoria = memoria
  buscador = raiz # buscador = objeto.raiz
  if buscador != None: # enquanto buscador não estiver vazio
   a.imprimir(buscador.e,memoria) # chama o imprimir a esquerda resolvendo de traz para frente (até o último valor a esquerda)

   if buscador == memoria: # se o buscado for igual ao primeiro valor o nó inicial
    print(f"[{buscador.valor}]",end=" ") 
   else:
    print(f"{buscador.valor}",end=" ") # caso contrário imprime assim
   a.imprimir(buscador.d,memoria) # chama o nó a direita desse nó  e repete o processo efetivamente buscando por toda a tabela pelo menor valor a esquerda de cada ramificção 

# ========================================== GRAFO ==========================================

class Grafo:
 def __init__(self):
  self.adj = {} # dicionário

 def adicionar_aresta(self, u, v):
  if u != v: # confere se você não inseriu o mesmo valor duas vezes
   if u not in self.adj: #se o vértice u não estiver no dicionário  
    self.adj[u] = []  # adiciona ele ao dicionário com uma lista 'valor':[] 
   if v not in self.adj: #se o vértice v não estiver no dicionário
    self.adj[v] = []  # adiciona ele ao dicionário com uma lista 'valor':[]
   self.adj[u].append(v) # adiciona a aresta v ao dicionário[u]
   self.adj[v].append(u) # adiciona a aresta u ao dicionário[v]
   print("Aresta adicionada!")
  else:
   print("Valor Inválido!")
   
 def adicionar_arco(self, u, v):
  if u not in self.adj: #se o vértice u não estiver no dicionário  
   self.adj[u] = []  # adiciona ele ao dicionário com uma lista 'valor':[]
  self.adj[u].append(v)  # arco = direcionado ou seja funciona em apenas uma direção

 def buscar_aresta(self, u, v): 
  if u in self.adj: # se o ponto de partida existe como chave no dicionário
   lista = [] # lista com todos os elementos conectados
   memoria = [] # guarda quais elementos já forma percorridos
   self.buscar_dicionario(self.adj[u],lista,memoria) # chama busca_dicionario
   if v in lista: # Confere se o outro ponto está conectado ao ponto de origem
    return True 
   else:
    return False
  else:
   return False

 def buscar_dicionario(self,buscar,lista,memoria):
  temp = [] # valor temporário que se tornará a lista de busca 
  for i in buscar:
   if i in self.adj and i not in memoria: # se o valor ainda não tiver sido percorrido
    memoria.append(i) # adiciona ele a lista de chaves percorridas
    for z in self.adj[i]: 
     if z not in lista: # se o elemento ainda não estiver na lista
      lista.append(z) # adiciona o elemento a lista
      temp.append(z) # adiciona o elemento ao temporário
  buscar = temp.copy() # buscar se torna uma cópia do temporário
  for i in buscar:
   if i in self.adj and i not in memoria: # se o elemento for uma chave no dicionário e não tiver sido percorrido ainda
    self.buscar_dicionario(buscar,lista,memoria) # chama a si mesmo (buscar_dicionario)
  
  
  

 def imprimir(self):
  print("\nLista de Adjacência do Grafo:")
  for vertice, vizinhos in self.adj.items():
   print(f"{vertice}: {vizinhos}") # imprime linha a linha uma lista de todos os vertices e seus adijacentes respectivamente

# ========================================== MENUS ==========================================

def menu_arvore(arvore):
    while True:
        print("\n========================================== MENU ÁRVORE BINÁRIA ==========================================")
        print("1 - Inserir nó")
        print("2 - Buscar valor")
        print("3 - Maior valor")
        print("4 - Menor valor")
        print("5 - Imprimir árvore")
        print("0 - Voltar ao menu principal")
        opc = input("Escolha: ")

        if opc == "1":
            valor = int(input("Valor a inserir: "))
            arvore.inserir(valor)
            print("Inserido!")
        elif opc == "2":
            valor = int(input("Valor a buscar: "))
            print("Encontrado!" if arvore.buscar(arvore.raiz,valor) else "Não encontrado.")
        elif opc == "3":
            print("Maior valor:", arvore.maior(arvore.raiz))
        elif opc == "4":
            print("Menor valor:", arvore.menor(arvore.raiz))
        elif opc == "5":
            memoria = []
            arvore.imprimir(arvore.raiz,memoria)
        elif opc == "0":
            break
        else:
            print("Opção inválida!")


def menu_grafo(grafo):
    while True:
        print("\n========================================== MENU GRAFO ==========================================")
        print("1 - Adicionar Aresta (não direcionada)")
        print("2 - Adicionar Arco (direcionado)")
        print("3 - Buscar Aresta/Arco")
        print("4 - Imprimir Grafo")
        print("0 - Voltar ao menu principal")
        opc = input("Escolha: ")

        if opc == "1":
            u = input("Vértice U: ")
            v = input("Vértice V: ")
            grafo.adicionar_aresta(u, v)
        elif opc == "2":
            u = input("Origem: ")
            v = input("Destino: ")
            grafo.adicionar_arco(u, v)
            print("Arco adicionado!")
        elif opc == "3":
            u = input("Origem: ")
            v = input("Destino: ")
            print("Existe ligação!" if grafo.buscar_aresta(u, v) else "Não existe ligação.")
        elif opc == "4":
            grafo.imprimir()
        elif opc == "0":
            break
        else:
            print("Opção inválida!")

# ========================================== MENU PRINCIPAL ==========================================

def main():
    arvore = AB()
    grafo = Grafo()

    while True:
        print("\n========================================== MENU PRINCIPAL ==========================================")
        print("1 - Usar Árvore Binária")
        print("2 - Usar Grafo")
        print("0 - Sair")
        opc = input("Escolha: ")

        if opc == "1":
            menu_arvore(arvore)
        elif opc == "2":
            menu_grafo(grafo)
        elif opc == "0":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida!")


# Execução
main()
