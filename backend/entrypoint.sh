echo "Inicializando o PostgreSQL"

while ! nc -z db 5432; do
  sleep 1
done

echo "PostgreSQL iniciado"

echo "$@"