class Escuela:

    def __init__(self, pid_escuela, pnombre):
        self.id_escuela = pid_escuela
        self.nombre = pnombre


class Curso:

    def __init__(self, pid_curso, pnombre, pcreditos):
        self.id_curso = pid_curso
        self.nombre = pnombre
        self.creditos = pcreditos


class Estudiante:

    def __init__(
        self,
        pid_estudiante,
        pnombres,
        papellidos,
        pcorreo,
        pid_escuela
    ):
        self.id_estudiante = pid_estudiante
        self.nombres = pnombres
        self.apellidos = papellidos
        self.correo = pcorreo
        self.id_escuela = pid_escuela


class Matricula:

    def __init__(
        self,
        pid_matricula,
        pid_estudiante,
        pid_curso,
        pciclo
    ):
        self.id_matricula = pid_matricula
        self.id_estudiante = pid_estudiante
        self.id_curso = pid_curso
        self.ciclo = pciclo