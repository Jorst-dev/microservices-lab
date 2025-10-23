# Laboratorio de Microservicios (Django + React)

## Arquitectura inicial
- auth-service/      → Autenticación y tokens JWT  
- blog-service/      → Publicaciones, autores y categorías  
- email-service/     → Notificaciones y formularios  
- frontend/          → Interfaz React  
- reverse-proxy/     → Balanceo / Gateway local  

### Servicios base:
- PostgreSQL (5432)  
- Redis (6379)  

---

## ✅ Checklist Día 1 — Fundamentos + Entorno Docker / Git
- [x] Repo inicializado y subido a GitHub  
- [x] Ramas: main, staging  
- [x] `.env.example` en la raíz  
- [x] README en cada servicio  
- [x] `auth-service/test_connection.py` añadido  
- [x] Contenedores PostgreSQL y Redis funcionando (`docker ps`)  

---

## 🚀 Día 2 — Microservicio Backend Auth (Django + DRF + JWT + PostgreSQL + Redis)

### 🎯 Objetivo general
Construir un microservicio de autenticación completamente independiente, que maneje usuarios, login y tokens JWT, corriendo en su propio contenedor Docker y conectado a PostgreSQL y Redis.

### 🧩 Conceptos clave
- Autenticación basada en JWT (JSON Web Tokens)  
- Estructura de un servicio Django aislado  
- Configuración de variables de entorno y dependencias  
- Cacheo y sesiones con Redis  
- Comunicación entre servicios vía API  

---

### ⚙️ Pasos principales implementados
1️⃣ Creación del proyecto Django y app `users` dentro de `auth-service/`.  
2️⃣ Configuración de `Dockerfile` para el microservicio `auth`.  
3️⃣ Actualización del `docker-compose.yml` para incluir el servicio `auth`.  
4️⃣ Instalación de dependencias en `requirements.txt`:  
