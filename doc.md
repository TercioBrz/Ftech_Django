# Docker compose:
docker compose down -v -> para derrubar os containers e apagar os volumes\
docker compose up -d --build -> inicia os containers em background

# Docker:
docker exec -it 'container' -> para executar e interagir com dentro do container\
docker logs -f 'container' -> ver os logs\
docker images -> ver as imagens

# Postgres:
psql -U postgres -> para entrar no bancos de dados com um user\
-d 'database' -> para interagir com o db\
\l -> para lista os db\
\dt -> para listas as tabelas do db\
\c 'db' -> para trocar de conexao com outro db

# Django:
python manage.py makemigrations \
python manage.py migrate

# Windows:
Get-Content -Raw "DB_postgres\SQL\sale_insert.sql" | docker exec -i DB_postgres psql -U postgres -d Sales
# Linux
docker exec -i DB_postgres psql -U postgres -d Sales < DB_postgres\SQL\sale_insert.sql

1. Criar uma query que retorne a renda mensal do cliente + 25%;
2. O total de funcionários do sexo masculino;
3. Funcionário que ganham entre 5.000 e 10.000;
4. Clientes que são solteiros e ganham entre 1.200 e 2.000;