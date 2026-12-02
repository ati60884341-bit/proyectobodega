-- Usuario administrador personal. Ejecutar DESPUÉS de 01..05.
-- Login: DNI 60884341 / contraseña admin123 (se guarda como hash BCrypt, rounds=12)
USE bd_bodega;

INSERT INTO empleados (clave_hash, es_activo, dni, nombres, apellidos, rol)
VALUES ('$2b$12$IRCxWK5p54uqyVXorhYRJ.BGoArL5Rk89uJkD/WS3F76CfDDc.WXG', 1,
        '60884341', 'Alejandro', 'Rioja', 'ADMINISTRADOR')
ON DUPLICATE KEY UPDATE clave_hash = VALUES(clave_hash), es_activo = 1, rol = 'ADMINISTRADOR';
