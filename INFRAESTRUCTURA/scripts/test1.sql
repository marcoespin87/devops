-- DELETE FROM clientes;
DELETE FROM FNS.CS
WHERE id_cliente IN (SELECT id_cliente FROM clientes);