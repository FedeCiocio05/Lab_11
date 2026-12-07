import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()

        self._nodes = DAO.get_stazioni(year)
        self._edges = DAO.get_tratte(year)

        self.G.add_nodes_from(self._nodes.values())

        for arco in self._edges:
            u = self._nodes[arco.id1]
            v = self._nodes[arco.id2]
            self.G.add_edge(u, v)
        # TODO

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())
        # TODO

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))
        #Altro modo per fare la stessa cosa:
        '''return self.G.degree(node)'''
        #NetworkX restituisce direttamente il grado del nodo come numero:
        #       per un grafo semplice, equivale al numero dei suoi vicini.
        # TODO

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)
        #Altro modo per fare la stessa cosa:
        '''return len(list(nx.connected_components(self.G)))'''
        #Funzione diretta di NetworkX
        # TODO

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)

        return a
        # TODO

    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)

        # devo eliminare il nodo origine
        albero_senza_start = []
        for nodo in albero:
            if nodo != start:
                albero_senza_start.append(nodo)

        return albero_senza_start

    def get_reachable_iterative(self, start):
        # parto dal nodo iniziale, che considero già visitato
        visitati = [start]
        da_visitare = [start]

        while da_visitare:
            # estraggo un nodo ancora da analizzare
            nodo_corrente = da_visitare.pop()

            # esamino i vicini del nodo corrente
            for vicino in self.G.neighbors(nodo_corrente):
                if vicino not in visitati:
                    # lo segno subito per non aggiungerlo più volte
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        # restituisco la lista dei nodi visitati tolto il primo (start)
        return visitati[1:]




    '''--------------------------oppure--------------------------'''

    # Metodo alternativo con NetworkX: ricerca in profondità (DFS)

    # def get_reachable_dfs_tree(self, start):
    #     # Costruisco l'albero DFS a partire dalla stazione iniziale
    #     albero = nx.dfs_tree(self.G, start)
    #
    #     # Restituisco i nodi dell'albero, esclusa la stazione iniziale
    #     return [nodo for nodo in albero if nodo != start]
    '''--------------------------oppure--------------------------'''

    # Metodo alternativo: ricerca DFS ricorsiva

    # def get_reachable_recursive(self, start):
    #     # La partenza risulta già visitata
    #     visitati = [start]
    #
    #     def visita(nodo):
    #         # Esamino i vicini del nodo corrente
    #         for vicino in self.G.neighbors(nodo):
    #             if vicino not in visitati:
    #                 # Registro il vicino prima di proseguire da lì
    #                 visitati.append(vicino)
    #                 visita(vicino)
    #
    #     # Avvio la visita dalla stazione iniziale
    #     visita(start)
    #
    #     # Escludo start, che è il primo elemento
    #     return visitati[1:]