from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self.mappa_filiali = {}
    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        #Svuoto il grafo
        self.G.clear()

        #aggiungo filiali come nodi
        self._nodes= DAO.get_all_filiali()


        for filiale in self._nodes:
            self.G.add_node(filiale.id)

        #popolo il dizionario
        #con chiave id filiale e valori sono le altre informazioni della filaile
        for filiale in self._nodes:
            self.mappa_filiali[filiale.id] = filiale

        #COLLEGAMENTI(ARCHI)

        self._edges = DAO.get_collegamenti()
        for row in self._edges:
            origine=row["origine"]
            destinazione=row["destinazione"]

            peso= float(row["peso_media"])

            if peso >= threshold:
                self.G.add_edge(origine,destinazione,weight=peso)



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO

        return len(self.G.edges)

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return len(self.G.nodes)

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        lista_archi= []

        for u,v,data in self.G.edges(data=True):
            lista_archi.append((u, v, data["weight"]))  #u = id del primo arco
                                                        #v = id del secondo arco
                                                        #data =  dizionario attributi (somma media)

        return lista_archi
