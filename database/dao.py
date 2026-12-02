from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_stazioni(anno_soglia):
        cnx = DBConnect.get_connection()

        if cnx is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = cnx.cursor(dictionary=True)

        try:
            query = """
                    SELECT s.id, s.nome, s.localita
                    FROM stazione s, tratta t
                    WHERE (s.id = t.id_stazione1 OR s.id = t.id_stazione2)
                        AND t.id_stazione1 <> t.id_stazione2
                        AND t.anno <= %s
                    GROUP BY s.id, s.nome, s.localita
                    """

            cursor.execute(query, (anno_soglia,))

            result = {}

            for riga in cursor:
                stazione = Stazione(
                    **riga
                )
                result[stazione.id] = stazione

            return result

        finally:
            cursor.close()
            cnx.close()

    @staticmethod
    def get_tratte(anno_soglia):
        cnx = DBConnect.get_connection()

        if cnx is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = cnx.cursor(dictionary=True)

        try:
            query = """
                    SELECT t.id_stazione1 AS id1, t.id_stazione2 AS id2
                    FROM tratta t
                    WHERE t.anno <= %s
                        AND t.id_stazione1 <> t.id_stazione2
                    """

            cursor.execute(query, (anno_soglia,))

            lista = []

            for riga in cursor:
                lista.append(Tratta(**riga)) #lista di tuple Tratta [(1, 2), (1, 3), (2, 4), ...]
            return lista

        finally:
            cursor.close()
            cnx.close()
    # TODO


