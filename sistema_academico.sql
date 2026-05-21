-- =====================================
-- SISTEMA ACADEMICO 
-- =====================================

DROP DATABASE IF EXISTS sistema_academico;
CREATE DATABASE sistema_academico;
USE sistema_academico;

SET FOREIGN_KEY_CHECKS=0;

DROP TABLE IF EXISTS matricula;
DROP TABLE IF EXISTS estudiante;
DROP TABLE IF EXISTS curso;
DROP TABLE IF EXISTS escuela;

SET FOREIGN_KEY_CHECKS=1;

-- =====================================
-- TABLA ESCUELA
-- =====================================

CREATE TABLE escuela (
    id_escuela INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

INSERT INTO escuela VALUES
(1,'ESCUELA PROFESIONAL DE INGENIERIA DE SISTEMAS'),
(2,'ESCUELA PROFESIONAL DE INGENIERIA CIVIL'),
(3,'ESCUELA PROFESIONAL DE ARQUITECTURA');

-- =====================================
-- TABLA CURSO
-- =====================================

CREATE TABLE curso (
    id_curso INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    creditos INT
);

INSERT INTO curso VALUES
(1,'Curso TDD',4),
(2,'Base de Datos',4),
(3,'Ingenieria de Software',5);

-- =====================================
-- TABLA ESTUDIANTE
-- =====================================

CREATE TABLE estudiante (
    id_estudiante INT AUTO_INCREMENT PRIMARY KEY,
    nombres VARCHAR(100),
    apellidos VARCHAR(100),
    correo VARCHAR(100),
    id_escuela INT,
    FOREIGN KEY(id_escuela)
    REFERENCES escuela(id_escuela)
);

INSERT INTO estudiante VALUES
(1,'ANDRES','QUISPE ROZAS','CORREO@DOMINIO.COM',1),
(8,'FEDERICO','GARCIA LORCA','CORREO@DOMINIO.COM',1),
(9,'Miguel','Huaman','miguel@test.com',1);

-- =====================================
-- TABLA MATRICULA
-- =====================================

CREATE TABLE matricula (
    id_matricula INT AUTO_INCREMENT PRIMARY KEY,
    id_estudiante INT,
    id_curso INT,
    ciclo VARCHAR(20),
    FOREIGN KEY(id_estudiante)
    REFERENCES estudiante(id_estudiante),
    FOREIGN KEY(id_curso)
    REFERENCES curso(id_curso)
);

INSERT INTO matricula VALUES
(1,1,1,'2026-I');

-- =====================================
-- PROCEDIMIENTOS
-- =====================================

DELIMITER $$

-- =========================
-- ESCUELA
-- =========================

CREATE PROCEDURE sp_escuela(
    IN accion VARCHAR(10),
    IN pid INT,
    IN pnombre VARCHAR(100)
)
BEGIN

    IF accion='I' THEN
        INSERT INTO escuela(nombre)
        VALUES(pnombre);

    ELSEIF accion='U' THEN
        UPDATE escuela
        SET nombre=pnombre
        WHERE id_escuela=pid;

    ELSEIF accion='D' THEN
        DELETE FROM escuela
        WHERE id_escuela=pid;
    END IF;

END$$

CREATE PROCEDURE sp_listar_escuela()
BEGIN
    SELECT *
    FROM escuela;
END$$

-- =========================
-- ESTUDIANTE
-- =========================

CREATE PROCEDURE sp_estudiante(
    IN accion VARCHAR(10),
    IN pid INT,
    IN pnombres VARCHAR(100),
    IN papellidos VARCHAR(100),
    IN pcorreo VARCHAR(100),
    IN pid_escuela INT
)
BEGIN

    IF accion='I' THEN
        INSERT INTO estudiante(
            nombres,
            apellidos,
            correo,
            id_escuela
        )
        VALUES(
            pnombres,
            papellidos,
            pcorreo,
            pid_escuela
        );

    ELSEIF accion='U' THEN
        UPDATE estudiante
        SET nombres=pnombres,
            apellidos=papellidos,
            correo=pcorreo,
            id_escuela=pid_escuela
        WHERE id_estudiante=pid;

    ELSEIF accion='D' THEN
        DELETE FROM estudiante
        WHERE id_estudiante=pid;
    END IF;

END$$

CREATE PROCEDURE sp_listar_estudiante()
BEGIN

    SELECT
        e.id_estudiante,
        e.nombres,
        e.apellidos,
        e.correo,
        es.nombre
    FROM estudiante e
    INNER JOIN escuela es
    ON e.id_escuela=es.id_escuela;

END$$

-- =========================
-- CURSO
-- =========================

CREATE PROCEDURE sp_curso(
    IN accion VARCHAR(10),
    IN pid INT,
    IN pnombre VARCHAR(100),
    IN pcreditos INT
)
BEGIN

    IF accion='I' THEN
        INSERT INTO curso(
            nombre,
            creditos
        )
        VALUES(
            pnombre,
            pcreditos
        );

    ELSEIF accion='U' THEN
        UPDATE curso
        SET nombre=pnombre,
            creditos=pcreditos
        WHERE id_curso=pid;

    ELSEIF accion='D' THEN
        DELETE FROM curso
        WHERE id_curso=pid;
    END IF;

END$$

CREATE PROCEDURE sp_listar_curso()
BEGIN
    SELECT *
    FROM curso;
END$$

-- =========================
-- MATRICULA
-- =========================

CREATE PROCEDURE sp_listar_matricula()
BEGIN

    SELECT
        m.id_matricula,
        e.nombres,
        c.nombre,
        m.ciclo
    FROM matricula m
    INNER JOIN estudiante e
    ON m.id_estudiante=e.id_estudiante
    INNER JOIN curso c
    ON m.id_curso=c.id_curso;

END$$

DELIMITER ;