-- https://www.sqlite.org/foreignkeys.html
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mail TEXT NOT NULL UNIQUE,
    contrasena_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tokens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token_hash TEXT NOT NULL,
    usuario INTEGER NOT NULL,
    validez INTEGER NOT NULL DEFAULT 1 CHECK (validez IN (0, 1)),
    FOREIGN KEY (usuario) REFERENCES usuarios(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS contribuciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario INTEGER,
    poi INTEGER,
    fecha TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (usuario) REFERENCES usuarios(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    FOREIGN KEY (poi) REFERENCES pois(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS pois (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    latitud REAL NOT NULL CHECK (latitud >= -90 AND latitud <= 90),
    longitud REAL NOT NULL CHECK (longitud >= -180 AND longitud <= 180)
);

CREATE TABLE IF NOT EXISTS buzones (
    id INTEGER PRIMARY KEY,
    FOREIGN KEY (id) REFERENCES pois(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS horarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    poi INTEGER NOT NULL,
    dia_semana INTEGER NOT NULL CHECK (dia_semana BETWEEN 1 AND 7),
    hora_apert TEXT NOT NULL CHECK (hora_apert GLOB '[0-2][0-9]:[0-5][0-9]'),
    hora_cierre TEXT NOT NULL CHECK (hora_cierre GLOB '[0-2][0-9]:[0-5][0-9]'),
    FOREIGN KEY (poi) REFERENCES pois(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS fuentes (
    id INTEGER PRIMARY KEY,
    potable INTEGER NOT NULL DEFAULT 1 CHECK (potable IN (0, 1)),
    FOREIGN KEY (id) REFERENCES pois(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS contenedores (
    id INTEGER PRIMARY KEY,
    FOREIGN KEY (id) REFERENCES pois(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS tipos_residuo (
    nombre TEXT PRIMARY KEY NOT NULL
);

CREATE TABLE IF NOT EXISTS contenedor_tipo_residuo (
    id INTEGER NOT NULL,
    tipo_residuo TEXT NOT NULL,
    PRIMARY KEY (id, tipo_residuo),
    FOREIGN KEY (id) REFERENCES contenedores(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (tipo_residuo) REFERENCES tipos_residuo(nombre)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
