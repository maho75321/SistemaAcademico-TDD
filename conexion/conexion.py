import mysql.connector
from mysql.connector import Error

class Conexion:

    def __init__(
        self,
        host="localhost",
        user="root",
        port=3306,
        password="",
        database="sistema_academico"
    ):
        self.host = host
        self.user = user
        self.port = port
        self.password = password
        self.database = database

    def conectar(self):
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                port=self.port,
                password=self.password,
                database=self.database
            )

            if conn.is_connected():
                print("Conexion correcta")
                return conn

        except Error as e:
            print("Error al conectar:", e)
            return None

    def ejecutar(self, consulta, params=()):
        conn = self.conectar()

        if conn:
            cursor = conn.cursor(buffered=True)

            try:
                cursor.execute(consulta, params)

                if consulta.strip().upper().startswith("SELECT"):
                    resultado = cursor.fetchall()
                else:
                    conn.commit()
                    resultado = []

                return resultado

            except Error as e:
                print("Error en consulta:", e)
                return None

            finally:
                cursor.close()
                conn.close()

    def ejecutar_procedimiento(self, proc, params=()):
        conn = self.conectar()

        if conn:
            cursor = conn.cursor(buffered=True)

            try:
                cursor.callproc(proc, params)

                resultados = []

                for result in cursor.stored_results():
                    resultados.extend(result.fetchall())

                conn.commit()
                return resultados

            except Error as e:
                print("Error procedimiento:", e)
                return None

            finally:
                cursor.close()
                conn.close()