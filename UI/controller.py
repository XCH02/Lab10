import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        #pulisco la listView
        self._view.lista_visualizzazione.controls.clear()

        #controllo che sia stato inserito il valore
        if self._view.importo_medio_minimo.value == "":
            self._view.show_alert("Inserire un valore")
            return
        #controllo che sia un numero
        try:
            soglia= float(self._view.importo_medio_minimo.value)

        except ValueError:
            self._view.show_alert("Inserire un numero valido")

        #costruisco il grafo, prendendo direttamente il grafo costruito nel model
        self._model.costruisci_grafo(soglia)

        #numero di filiali (nodi) e collegamenti(archi)
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}"))

        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}"))
        #Creo il layout- collegamenti della stampa
        contatore= 1
        for arco in self._model.get_all_edges():
            origine = self._model.mappa_filiali[arco[0]]
            destinazione = self._model.mappa_filiali[arco[1]]
            peso= arco[2]
            self._view.lista_visualizzazione.controls.append(ft.Text(f" {contatore}) [{origine} --> {destinazione}] -- Importo medio per bonifico : € {peso:.2f}"))
            self._view.update()
            contatore= contatore+1


        self._view.update()