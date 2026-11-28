-- https://www.sqlite.org/foreignkeys.html
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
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
	coordenadas INTEGER NOT NULL,
	FOREIGN KEY (coordenadas) REFERENCES coordenadas(id)
);

CREATE TABLE IF NOT EXISTS coordenadas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    latitud REAL NOT NULL CHECK (latitud >= -90 AND latitud <= 90),
    longitud REAL NOT NULL CHECK (longitud >= -180 AND longitud <= 180),
);

CREATE TABLE IF NOT EXISTS poligonales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cerrada INTEGER NOT NULL DEFAULT 1 CHECK (cerrada IN (0, 1)),
);

CREATE TABLE IF NOT EXISTS coord_poligonal (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
	id_coord INTEGER NOT NULL,
	id_polig INTEGER NOT NULL,
    FOREIGN KEY (id_coord) REFERENCES coordenadas(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    FOREIGN KEY (id_polig) REFERENCES poligonales(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

CREATE TABLE IF NOT EXISTS tipos_zona (
	nombre TEXT PRIMARY KEY,
);

CREATE TABLE IF NOT EXISTS zonas (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nombre TEXT NOT NULL,
	tipo_zona TEXT NOT NULL,
	envolvente INTEGER NOT NULL,
	FOREIGN KEY (tipo_zona) REFERENCES tipos_zona(nombre),
	FOREIGN KEY (envolvente) REFERENCES poligonales(id)
);

CREATE TABLE IF NOT EXIST poi_zonas (
	id_poi INTEGER NOT NULL,
	id_zona INTEGER NOT NULL,
	PRIMARY KEY (id_poi,id_zona)
);

CREATE TABLE IF NOT EXISTS buzones (
    id INTEGER PRIMARY KEY,
    FOREIGN KEY (id) REFERENCES pois(id)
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
    id_contenedor INTEGER NOT NULL,
    tipo_residuo TEXT NOT NULL,
    PRIMARY KEY (id_contenedor, tipo_residuo),
    FOREIGN KEY (id_contenedor) REFERENCES contenedores(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (tipo_residuo) REFERENCES tipos_residuo(nombre)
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
