import unittest
from conexion.conexion import Conexion

class TestConexion(unittest.TestCase):

    def setUp(self):
        self.db = Conexion(
            host="localhost",
            user="root",
            password="",
            database="sistema_academico"
        )

    def test_conexion(self):
        conn = self.db.conectar()
        self.assertIsNotNone(
            conn,
            "La conexión debería establecerse"
        )

    def test_insertar_y_consultar(self):

        self.db.ejecutar(
            "INSERT INTO escuela(nombre) VALUES(%s)",
            ("Escuela TDD",)
        )

        resultado = self.db.ejecutar(
            "SELECT * FROM escuela WHERE nombre=%s",
            ("Escuela TDD",)
        )

        self.assertTrue(
            len(resultado) > 0,
            "Debe devolver registros"
        )

if __name__ == "__main__":
    unittest.main()