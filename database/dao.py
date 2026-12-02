from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    def get_stazioni(self, anno_soglia):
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

    def get_tratte(self):
        cnx = DBConnect.get_connection()

        if cnx is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = cnx.cursor(dictionary=True)

        try:
            query = """
                     
                    """

            cursor.execute(query)

            lista = []

            for riga in cursor:
                pass

            return lista

        finally:
            cursor.close()
            cnx.close()
    # TODO


