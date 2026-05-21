# SistemaAcademico - TDD

## Descripción del Proyecto

SistemaAcademico es un proyecto desarrollado en Python y MySQL orientado a la aplicación del Desarrollo Dirigido por Pruebas (TDD - Test Driven Development), implementado como parte de la Guía de Laboratorio 06 del curso Ingeniería de Software.

El sistema permite gestionar información académica mediante clases relacionadas con Escuela, Estudiante, Curso y Matrícula, utilizando procedimientos almacenados y pruebas automatizadas.

---

# Objetivo

Aplicar el Desarrollo Dirigido por Pruebas (TDD) mediante la implementación y validación de pruebas unitarias en un sistema académico desarrollado con Python y MySQL.

---

# Tecnologías Utilizadas

- Python 3
- MySQL
- XAMPP
- mysql-connector-python
- unittest
- Visual Studio Code

---

# Estructura del Proyecto

```text
SistemaAcademico
│
├── conexion
│   └── conexion.py
│
├── dao
│   └── DAO.py
│
├── modelo
│   └── modelo.py
│
├── test
│   ├── conexion
│   │   └── TestConexion.py
│   │
│   └── daos
│       └── TestDAO.py
│
├── sistema_academico.sql
└── README.md