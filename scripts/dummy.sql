-- https://www.sqlite.org/c3ref/last_insert_rowid.html
PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- Logroño y Nájera

INSERT INTO tipos_zona (nombre)
VALUES ('Ciudad');

INSERT INTO zonas (nombre, tipo_zona)
VALUES ('Logroño', 'Ciudad'), ('Nájera', 'Ciudad');

-- Tipos de residuo
INSERT INTO tipos_residuo (nombre)
VALUES ('Plástico'), ('Orgánico');

-- Fuentes
INSERT INTO coordenadas (latitud, longitud) VALUES (42.467088, -2.424418);
INSERT INTO pois (nombre, coordenadas) VALUES ('Fuente', last_insert_rowid());
INSERT INTO fuentes (id, potable) VALUES (last_insert_rowid(),1);
INSERT INTO poi_zonas (id_poi, id_zona)
VALUES (last_insert_rowid(), (SELECT id FROM zonas WHERE nombre='Logroño' AND tipo_zona='Ciudad'));

INSERT INTO coordenadas (latitud, longitud) VALUES (42.463399, -2.428455);
INSERT INTO pois (nombre, coordenadas) VALUES ('Fuente', last_insert_rowid());
INSERT INTO fuentes (id, potable) VALUES (last_insert_rowid(),1);
INSERT INTO poi_zonas (id_poi, id_zona)
VALUES (last_insert_rowid(), (SELECT id FROM zonas WHERE nombre='Logroño' AND tipo_zona='Ciudad'));

INSERT INTO coordenadas (latitud, longitud) VALUES (42.464184, -2.418851);
INSERT INTO pois (nombre, coordenadas) VALUES ('Fuente', last_insert_rowid());
INSERT INTO fuentes (id, potable) VALUES (last_insert_rowid(),1);
INSERT INTO poi_zonas (id_poi, id_zona)
VALUES (last_insert_rowid(), (SELECT id FROM zonas WHERE nombre='Logroño' AND tipo_zona='Ciudad'));

INSERT INTO coordenadas (latitud, longitud) VALUES (42.416100, -2.733604);
INSERT INTO pois (nombre, coordenadas) VALUES ('Fuente', last_insert_rowid());
INSERT INTO fuentes (id, potable) VALUES (last_insert_rowid(),1);
INSERT INTO poi_zonas (id_poi, id_zona)
VALUES (last_insert_rowid(), (SELECT id FROM zonas WHERE nombre='Nájera' AND tipo_zona='Ciudad'));

-- Contenedor de plástico
INSERT INTO coordenadas (latitud, longitud) VALUES (42.466712, -2.426755);
INSERT INTO pois (nombre, coordenadas) VALUES ('Contenedor de plástico', last_insert_rowid());
INSERT INTO contenedores (id) VALUES (last_insert_rowid());
INSERT INTO poi_zonas (id_poi, id_zona)
VALUES (last_insert_rowid(), (SELECT id FROM zonas WHERE nombre='Logroño' AND tipo_zona='Ciudad'));

INSERT INTO contenedor_tipo_residuo (id_contenedor, tipo_residuo)
VALUES (last_insert_rowid(), 'Plástico');

-- Contenedor orgánico
INSERT INTO coordenadas (latitud, longitud) VALUES (42.463131, -2.429121);
INSERT INTO pois (nombre, coordenadas) VALUES ('Contenedor orgánico', last_insert_rowid());
INSERT INTO contenedores (id) VALUES (last_insert_rowid());
INSERT INTO poi_zonas (id_poi, id_zona)
VALUES (last_insert_rowid(), (SELECT id FROM zonas WHERE nombre='Logroño' AND tipo_zona='Ciudad'));

INSERT INTO contenedor_tipo_residuo (id_contenedor, tipo_residuo)
VALUES (last_insert_rowid(), 'Orgánico');

COMMIT;
