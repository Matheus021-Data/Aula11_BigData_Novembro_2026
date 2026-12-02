CREATE DATABASE bd_aula11_out2026;

USE bd_aula11_out2026;

SYSTEM cls #apagar terminal

SHOW TABLE;

CREATE TABLE tb_produtos(
    id INT AUTO_INCREMENT PRIMARY KEY,
    produto VARCHAR(255),
    preco DECIMAL(10,2),
    vendidos INT
);