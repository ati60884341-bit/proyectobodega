-- [Semana 31] Escenario cliente-servidor: ejecutar SOLO en la PC servidor (PC 1).
-- No hace falta si la base de datos está en esta misma PC (localhost).
-- Cambie la clave antes de usarlo; la misma va en config.ini de las PC cliente.
CREATE USER IF NOT EXISTS 'app_user'@'%' IDENTIFIED BY 'CambieEstaClave';
GRANT ALL PRIVILEGES ON bd_bodega.* TO 'app_user'@'%';
FLUSH PRIVILEGES;
