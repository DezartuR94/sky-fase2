# Diseño de Arquitectura de Microservicios

# Proyecto Fase 1 y 2– Fundamentos de DevOps

# Empresa Sky

---

# 1. Introducción

En este documento se presenta el diseño de arquitectura de microservicios para la empresa Sky.  
La finalidad de esta fase es planificar la solución antes de programarla, definiendo los servicios principales, su comunicación, sus responsabilidades, los flujos de uso, el plan de Docker y la estrategia DevOps.

Esta arquitectura se mantiene sencilla porque corresponde a la Fase 1 del proyecto. La implementación del código se realizará en fases posteriores.

---

# 2. Objetivo de la Arquitectura

Diseñar una solución basada en microservicios que permita a Sky gestionar clientes, validar información, generar notificaciones y registrar cambios importantes del sistema.

La arquitectura busca cumplir con los siguientes objetivos:

- Separar responsabilidades entre servicios.
- Facilitar el mantenimiento del sistema.
- Permitir que cada microservicio pueda crecer de forma independiente.
- Preparar el proyecto para utilizar Docker.
- Preparar el proyecto para CI/CD con GitHub Actions.
- Aplicar principios básicos de DevOps y mejora continua.

---

# 3. Arquitectura General Propuesta

La solución estará formada por dos microservicios principales:

1. `client-service`
2. `notification-service`

El servicio de clientes será el encargado de administrar la información de los clientes.  
El servicio de notificaciones será el encargado de registrar avisos y auditorías cuando ocurra un cambio importante.

---

# 4. Diagrama de Arquitectura

```text
+-------------------+
|     Usuario       |
| Navegador / API   |
+---------+---------+
          |
          | HTTP / REST
          v
+-------------------+
|  client-service   |
|  Puerto: 8000     |
|-------------------|
| - Crear cliente   |
| - Consultar       |
| - Actualizar      |
| - Eliminar        |
| - Validar datos   |
+---------+---------+
          |
          | REST interno
          v
+------------------------+
| notification-service   |
| Puerto: 8001           |
|------------------------|
| - Enviar notificación  |
| - Registrar auditoría  |
| - Guardar eventos      |
+------------------------+
```

# 5. Flujo de la Aplicación

## Crear Cliente

1. El usuario envía una solicitud POST.
2. El sistema valida RFC, email y teléfono.
3. Se almacena la información del cliente.
4. Se devuelve una respuesta HTTP 201.
5. Se genera un evento de creación.

## Consultar Cliente

1. El usuario solicita información mediante GET.
2. El sistema busca el cliente.
3. Se devuelve la información encontrada.

## Actualizar Cliente

1. El usuario envía una solicitud PUT.
2. El sistema valida nuevamente los datos.
3. Se actualiza la información.
4. Se devuelve una respuesta HTTP 200.

## Eliminar Cliente

1. El usuario envía una solicitud DELETE.
2. El sistema elimina el cliente.
3. Se registra el evento de eliminación.

---

# 6. Plan de Docker

Para facilitar el despliegue y la portabilidad de la aplicación, se utilizará Docker.

El contenedor incluirá:

- Python 3.11
- Código fuente de la aplicación
- Dependencias instaladas desde requirements.txt
- Exposición del puerto 5000

## Flujo:

Código Fuente → Dockerfile → Imagen Docker → Contenedor Docker → Aplicación

Comandos principales:

```bash
docker build -t sky-fase2 .
docker run -p 5000:5000 sky-fase2
```

---

# 7. Plan de CI/CD con GitHub Actions

El proyecto utilizará GitHub Actions para automatizar verificaciones de calidad.

Pipeline propuesto:

Push o Pull Request → GitHub Actions → Lint → Tests → Resultado

Job 1: Lint

Herramienta:

- flake8

Objetivos:

- Detectar errores de estilo.
- Mantener código limpio.

Job 2: Test

Herramienta:

- pytest

Objetivos:

- Validar endpoint health.
- Validar creación de clientes.
- Validar listado de clientes.
- Validar consulta por ID.
- Validar RFC inválido.

---

# 8. Despliegue en AWS EC2

La aplicación será desplegada en una instancia EC2.

Configuración propuesta:

- AMI: Ubuntu 22.04
- Tipo: t2.micro
- Puerto SSH: 22
- Puerto aplicación: 5000

## Proceso:

1. Crear instancia EC2.
2. Configurar Security Group.
3. Conectarse por SSH.
4. Clonar repositorio GitHub.
5. Instalar dependencias.
6. Ejecutar aplicación.
7. Verificar endpoint /health.

---

# 9. Flujo de Solicitudes de Cambios y Mejoras

## Registro de Issue

Toda mejora inicia con un Issue en GitHub.

Ejemplos:

- Corregir validación RFC.
- Agregar endpoint.
- Actualizar documentación.

## Creación de Rama

Ejemplos:

feature/clientes

feature/validacion-rfc

fix/error-api

## Desarrollo

El desarrollador realiza cambios en su rama.

## Pull Request

Los cambios se envían mediante Pull Request hacia main.

## Revisión

Se revisa:

- Funcionamiento
- Calidad de código
- Pruebas
- Documentación

## Criterios de Aceptación

- Lint exitoso.
- Tests exitosos.
- Código funcional.
- Documentación actualizada.

## Merge

Una vez aprobado, el Pull Request se integra a main.

## Despliegue

La nueva versión puede desplegarse en AWS EC2.

---

# 10. Estrategia de Versionamiento

Versiones propuestas:

v1.0.0 – Diseño inicial

v1.1.0 – Correcciones de documentación

v2.0.0 – API Flask implementada

v2.1.0 – Tests automatizados

v2.2.0 – Despliegue AWS

---

# 11. Conclusión

La arquitectura propuesta permite organizar el sistema de Sky de forma escalable y mantenible. Además, incorpora buenas prácticas de DevOps mediante Docker, GitHub Actions, control de cambios, versionamiento y despliegue en AWS EC2, preparando el proyecto para su implementación en la Fase 2.
