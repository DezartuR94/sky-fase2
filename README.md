# Proyecto Fase 2 – Fundamentos de DevOps

# Empresa Sky – Diseño de Arquitectura de Microservicios

---

# Descripción del Proyecto

Este proyecto corresponde a la Fase 1 de la materia Fundamentos de DevOps.

El objetivo del proyecto es diseñar la arquitectura de una solución basada en microservicios para la empresa Sky, aplicando conceptos de:

- Domain-Driven Design (DDD)
- Arquitectura de Microservicios
- API REST
- Docker
- CI/CD
- GitFlow
- DevOps

En esta fase no se implementa código funcional. El enfoque principal es diseñar, documentar y planificar la arquitectura que será desarrollada en fases posteriores.

---

# Objetivo General

Diseñar una plataforma basada en microservicios que permita a la empresa Sky gestionar clientes, validar información, registrar notificaciones y preparar el proyecto para su futura implementación con Docker y automatización DevOps.

---

# Funcionalidades Planeadas

La solución propuesta permitirá:

- Registrar clientes
- Consultar clientes
- Actualizar clientes
- Eliminar clientes
- Validar datos (RFC, email, teléfono)
- Registrar notificaciones
- Registrar auditoría de cambios
- Separar servicios en microservicios independientes
- Preparar despliegue con Docker
- Automatizar procesos con GitHub Actions

---

# Microservicios Diseñados

# 1. client-service

Responsabilidades:

- Crear clientes
- Consultar clientes
- Actualizar clientes
- Eliminar clientes
- Validar información

Puerto propuesto:

```text
8000
```

# Notification-service

Responsabilidades:

- Generar notificaciones.
- Registrar eventos importantes.
- Registrar auditoría de cambios.
- Mantener historial de operaciones relevantes.

Puerto propuesto: 8001

# Estructura del proyecto

sky-devops/
│
├── docs/
│ ├── DDD.md
│ ├── API.md
│ └── architecture.md
│
├── README.md
├── .gitignore
│
└── futura-implementacion/

# Domain-Driven Design Aplicado

Durante el análisis del dominio se identificaron los siguientes elementos:

## Dominio Principal

- Gestión de Clientes

## Subdominios

- Administración de Datos de Clientes.
- Validación de Datos.
- Notificaciones y Auditoría.

## Contextos Delimitados

- Contexto de Clientes.
- Contexto de Notificaciones.

---

# Arquitectura Propuesta

La solución está basada en una arquitectura de microservicios.

## Servicios principales:

- client-service
- notification-service

## Flujo general:

Usuario --> Client-Service --> Notification-Service

# Estrategia DevOps

El proyecto adopta prácticas DevOps para facilitar el desarrollo y despliegue continuo.

## Elementos considerados:

- Git como sistema de control de versiones.
- GitHub para almacenamiento del repositorio.
- GitFlow para gestión de ramas.
- GitHub Actions para integración continua.
- Docker para contenerización.
- AWS EC2 para despliegue futuro.

# Flujo de Trabajo GitFlow

Las ramas propuestas son:
main
develop
feature/_
hotfix/_

## proceso:

1. Crear Issue.
2. Crear rama feature.
3. Realizar cambios.
4. Crear Pull Request.
5. Revisar código.
6. Aprobar cambios.
7. Merge a main.
8. Despliegue.

# Plan de Docker

La implementación futura utilizará Docker para simplificar despliegues.

## Objetivos:

- Portabilidad.
- Facilidad de configuración.
- Entornos consistentes.
- Escalabilidad.

## Comandos previstos:

docker build -t sky-app .
docker run -p 5000:5000 sky-app

# Plan de CI/CD

GitHub Actions será utilizado para automatizar validaciones.

Pipeline propuesto:
Push --> Lint --> Tests --> Resultado.

## Validaciones:

- Calidad de código.
- Pruebas automatizadas.
- Verificación de errores.

# Tecnologías Utilizadas

- Python
- Flask
- Git
- GitHub Actions
- Docker
- AWS EC2

# Implementación Futura:

Durante la Fase 2 se desarrollará:

- API REST funcional.
- CRUD de clientes.
- Persistencia de datos.
- Pruebas automatizadas.
- Dockerfile.
- GitHub Actions.
- Despliegue en AWS EC2.

# Conclusión

La Fase 1 permitió definir la arquitectura completa de la solución para la empresa Sky. Mediante DDD, arquitectura de microservicios y prácticas DevOps se establecieron las bases para la construcción de una aplicación escalable y mantenible.

La documentación generada servirá como referencia para la implementación práctica de la Fase 2.
