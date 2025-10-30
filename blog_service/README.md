1 PARA CERRAR TODO

Desde tu carpeta del proyecto (microservices-lab):

# 1️⃣ Apagar los contenedores
docker compose down

# 2️⃣ (Opcional) Eliminar imágenes y volúmenes (si quieres limpiar todo completamente)
docker compose down --volumes --rmi all


💡 Usa el segundo comando solo si quieres empezar totalmente desde cero (borrará datos y contenedores de la BD también).

2 PARA LEVANTAR Y EJECUTAR TODO DESDE CERO

Ejecuta estos comandos en orden, estando dentro de la carpeta raíz del proyecto:
J:\GitHub\microservices-lab

# 1️⃣ Levantar todos los servicios en segundo plano y construir las imágenes
docker compose up -d --build blog

# 2️⃣ Verificar que los contenedores estén corriendo
docker compose ps

# 3️⃣ Entrar al contenedor del blog service
docker exec -it blog_service bash

# 4️⃣ Dentro del contenedor, aplicar las migraciones
python manage.py migrate

# 5️⃣ (Opcional si no lo has hecho antes) ejecutar el seed para cargar datos de prueba
python manage.py seed_blog

# 6️⃣ Salir del contenedor
exit

🧭 🔹 Para verificar en el navegador

Cuando todo esté corriendo, abre estos 3 enlaces:

🩺 Health Check:
👉 http://localhost:8001/healthz/

Debería mostrar:

{ "db": true, "redis": true }


📄 Posts (lista):
👉 http://localhost:8001/api/posts/

🗂️ Categories (lista):
👉 http://localhost:8001/api/categories/