from conexion.conexion import Conexion
from modelo.modelo import Escuela
from modelo.modelo import Estudiante
from modelo.modelo import Curso
from modelo.modelo import Matricula


# =========================
# ESCUELA DAO
# =========================

class EscuelaDAO:

    def __init__(self):
        self.conexion = Conexion()

    def mantenimiento(self, accion, escuela: Escuela):

        return self.conexion.ejecutar_procedimiento(
            "sp_escuela",
            (
                accion,
                escuela.id_escuela,
                escuela.nombre
            )
        )

    def listar(self):

        return self.conexion.ejecutar_procedimiento(
            "sp_listar_escuela"
        )


# =========================
# ESTUDIANTE DAO
# =========================

class EstudianteDAO:

    def __init__(self):
        self.conexion = Conexion()

    def mantenimiento(self, accion, estudiante: Estudiante):

        return self.conexion.ejecutar_procedimiento(
            "sp_estudiante",
            (
                accion,
                estudiante.id_estudiante,
                estudiante.nombres,
                estudiante.apellidos,
                estudiante.correo,
                estudiante.id_escuela
            )
        )

    def listar(self):

        return self.conexion.ejecutar_procedimiento(
            "sp_listar_estudiante"
        )


# =========================
# CURSO DAO
# =========================

class CursoDAO:

    def __init__(self):
        self.conexion = Conexion()

    def mantenimiento(self, accion, curso: Curso):

        return self.conexion.ejecutar_procedimiento(
            "sp_curso",
            (
                accion,
                curso.id_curso,
                curso.nombre,
                curso.creditos
            )
        )

    def listar(self):

        return self.conexion.ejecutar_procedimiento(
            "sp_listar_curso"
        )


# =========================
# MATRICULA DAO
# =========================

class MatriculaDAO:

    def __init__(self):
        self.conexion = Conexion()

    def listar(self):

        return self.conexion.ejecutar_procedimiento(
            "sp_listar_matricula"
        )