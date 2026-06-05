# Infraestructura AWS EC2

## Proyecto Fase 2 – Fundamentos de DevOps

## Empresa Sky

---

# 1. Descripción General

La aplicación Sky Fase 2 será desplegada en una instancia EC2 de AWS.

La infraestructura consiste en una aplicación Flask ejecutándose sobre Ubuntu 22.04 LTS en una instancia t2.micro. La aplicación expone una API REST para la gestión de clientes y utiliza un archivo JSON como persistencia de datos.

---

# 2. Arquitectura de Infraestructura

```text
Usuario
   |
   v
Navegador / Postman
   |
   v
AWS EC2
   |
   v
Aplicación Flask
   |
   v
data/clientes.json
```

# 3. Configuración de EC2

- Proveedor cloud: AWS
- Servicio utilizado: EC2
- Sistema operativo: Ubuntu Server 22.04 LTS
- Tipo de instancia: t2.micro
- Puerto SSH: 22
- Puerto de la aplicación: 5000
- Método de acceso: SSH mediante archivo .pem

# 4. Security Group

El Security Group permite el acceso a la instancia mediante los siguientes puertos:

- Tipo SSH Puerto 22 - Acceso remoto a la instancia

- Tipo Custom TCP Puerto 5000 - Acceso a la app Flask

# 5. Despliegue

Los pasos generales para el despliegue son:

1. Crear una instancia EC2 en AWS.
2. Configurar el Security Group con los puertos 22 y 5000.
3. Conectarse a la instancia mediante SSH.
4. Instalar Python, pip y Git.
5. Clonar el repositorio del proyecto.
6. Instalar dependencias desde requirements.txt.
7. Ejecutar la aplicación Flask.
8. Verificar el endpoint /health desde el navegador.

# 6. Comandos utilizados en EC2

```bash
sudo apt update
sudo apt install python3 python3-pip git -y
git clone URL_DEL_REPOSITORIO
cd NOMBRE_DEL_REPOSITORIO
pip3 install -r requirements.txt
python3 -m app.main
```

# 7. Verificación de la Aplicación

La aplicación se verifica accediendo desde el navegador a:
http://IP_PUBLICA:5000/health

## Respuesta esperada:

{
"status": "ok"
}

# 8. GitHub Actions

El proyecto incluye un workflow de integración continua en:
.github/workflows/ci.yml

Este workflow ejecuta:

- flake8
- pytest

Esto permite validar automáticamente la calidad del código y el correcto funcionamiento de las pruebas cada vez que se realiza un push o un pull request hacia la rama main.

# 9. Evidencias

## Captura 1 - Instancia EC2

(Insertar captura aquí)

## Captura 2 - Security Group

(Insertar captura aquí)

## Captura 3 - Endpoint Health

(Insertar captura aquí)

## Captura 4 - GitHub Actions

(Insertar captura aquí)

# 10. Conclusión

La infraestructura propuesta permite ejecutar la aplicación Flask de Sky en la nube mediante AWS EC2. Además, se integran prácticas básicas de DevOps como control de versiones, pruebas automatizadas, validación de código, Docker e integración continua con GitHub Actions.
