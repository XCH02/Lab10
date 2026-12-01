from database.DB_connect import DBConnect
from model.filiale import Filiale
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    #Implemento tutti i metodi per creare nodi e archi

    @staticmethod
    def get_all_filiali():  #nodi
        cnx=DBConnect.get_connection()

        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor=cnx.cursor(dictionary=True)
        result = []
        query = "SELECT * FROM filiale"

        try:
            cursor.execute(query)

            for row in cursor:
                fil = Filiale(row["id"],
                              row["codice"],
                              row["nome"],
                              row["citta"],
                              row["provincia"],
                              row["latitudine"],
                              row["longitudine"])

                result.append(fil)

        except Exception as e:
            print(f"Erorre query nel get_all_filiali: {e}")
            return None

        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod
    def get_collegamenti():
        cnx=DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor=cnx.cursor(dictionary=True)
        result = []
        query = """SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS origine,
                          GREATEST(id_filiale_origine, id_filiale_destinazione) AS destinazione,
                          AVG(importo) AS peso_media
                          FROM bonifico
                          GROUP BY LEAST(id_filiale_origine, id_filiale_destinazione),
                                   GREATEST(id_filiale_origine, id_filiale_destinazione)
                """
                #LEAST mi restituisce il valore più piccolo tra i due valori
                #GREATEST mi restituisce invece quello più grando tra i  due
                #Es:    (1,2) e (2,1) vanno nello stesso gruppo, perché LEAST(1,2)=1 e GREATEST(2,5) = 5
                #Cosi tratto una coppia di valori non orientati, perché senza LEAST e GREATEST mi vengono due archi distinti
                #Il group by mi dice di raggrupparmi tutti i bonifici tra ude filiali uguali senza considerare la direzione
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(row)

        except Exception as e:
            print(f"Erorre query nel get_collegamenti: {e}")
            return None
        finally:
            cursor.close()
            cnx.close()

        return result
