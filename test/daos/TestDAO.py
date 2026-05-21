import unittest
from dao.DAO import EscuelaDAO, EstudianteDAO, CursoDAO, MatriculaDAO
from modelo.modelo import Escuela, Estudiante, Curso

class TestEscuelaDAO(unittest.TestCase):

    def setUp(self):
        self.dao = EscuelaDAO()

    def test_mantenimiento_insertar(self):

        escuela = Escuela(0, "Escuela TDD")

        resultado = self.dao.mantenimiento(
            "I",
            escuela
        )

        self.assertIsNotNone(resultado)

    def test_listar(self):

        resultado = self.dao.listar()

        self.assertIsInstance(
            resultado,
            list
        )
class TestEstudianteDAO(unittest.TestCase):

    def setUp(self):
        self.dao = EstudianteDAO()

    def test_mantenimiento_insertar(self):

        estudiante = Estudiante(
            0,
            "Miguel",
            "Huaman",
            "miguel@test.com",
            1
        )

        resultado = self.dao.mantenimiento(
            "I",
            estudiante
        )

        self.assertIsNotNone(resultado)

    def test_listar(self):

        resultado = self.dao.listar()

        self.assertIsInstance(
            resultado,
            list
        )

class TestCursoDAO(unittest.TestCase):

    def setUp(self):
        self.dao = CursoDAO()

    def test_mantenimiento_insertar(self):

        curso = Curso(
            0,
            "Curso TDD",
            4
        )

        resultado = self.dao.mantenimiento(
            "I",
            curso
        )

        self.assertIsNotNone(resultado)

    def test_listar(self):

        resultado = self.dao.listar()

        self.assertIsInstance(
            resultado,
            list
        )
class TestMatriculaDAO(unittest.TestCase):

    def setUp(self):
        self.dao = MatriculaDAO()

    def test_listar(self):

        resultado = self.dao.listar()

        self.assertIsInstance(
            resultado,
            list
        )


if __name__ == "__main__":
    unittest.main()