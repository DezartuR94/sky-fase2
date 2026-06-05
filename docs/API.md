# Diseño de API REST

## Proyecto Fase 1 y 2 – Fundamentos de DevOps

### Empresa Sky

---

# 1 Introducción

En este documento se presenta el diseño de la API REST para la empresa Sky.

La API permitirá la comunicación entre los usuarios y los microservicios, así como la comunicación interna entre servicios. Se documentan los endpoints CRUD, los modelos JSON, las validaciones y los códigos HTTP esperados.

En esta Fase 1 solamente se diseña la API. La implementación se realizará en fases posteriores.

---

# 2 Microservicios de la API

La arquitectura utiliza dos microservicios:

- client-service
- notification-service

---

# 3 API de client-service

Puerto propuesto:

```text
8000
```

---

# 4. Ruta Base

La ruta base del servicio de clientes será:

```text
/api/clientes

En la Fase 2, la app Flask utilizará el puerto:
5000
```

---

# 5. Modelo de Cliente

{
"id": 1,
"nombre": "Juan Pérez",
"email": "juan@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8123456789"
}

## Campo del modelo

- id: Identificador único del cliente.
- nombre: Nombre completo del cliente.
- email: Correo electrónico del cliente.
- rfc: RFC del cliente.
- telefono: Teléfono de 10 dígitos.

# 6. Validaciones

Antes de registrar o actualizar un cliente, la API deberá validar los campos principales.

## Validación de RFC

El RFC debe cumplir con un formato mexicano básico: 4 letras + 6 digitos +3 caracteres alfanuméricos. Por ejemplo JUAP900101ABC

## Validación ed Email

El correo electrónico debe tener un formato válido.
Por ejemplo: cliente@email.com

## Validación de Teléfono

El teléfono debe contener 10 digitos.
Por ejemplo: 8261002626

# 7. Endpoints de la API

## 7.1 Health Check

GET /health
Este endpoint permite verificar que la aplicación esté funcionando correctamente.
Response 200
{
"status": "ok"
}

## 7.2 Listar clientes

GET /api/clientes
Este endpoint permite consultar todos los clientes registrados en el sistema.
Response 200
[
{
"id": 1,
"nombre": "Juan Pérez",
"email": "juan@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8123456789"
}
]

## 7.3 Crear cliente

POST /api/clientes
Este endpoint permite registrar un nuevo cliente.
Request
{
"nombre": "Juan Pérez",
"email": "juan@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8123456789"
}

Response 201
{
"id": 1,
"nombre": "Juan Pérez",
"email": "juan@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8123456789"
}

Response 400
{
"error": "El RFC no tiene un formato válido."
}

## 7.4 Obtener cliente por ID

GET /api/clientes/{id}
Este endpoint permite consultar la información de un cliente específico.
Response 200
{
"id": 1,
"nombre": "Juan Pérez",
"email": "juan@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8123456789"
}

Response 404
{
"error": "Cliente no encontrado."
}

## 7.5 Actualizar cliente

PUT /api/clientes/{id}
Este endpoint permite modificar la información de un cliente existente.
Request
{
"nombre": "Juan Pérez Actualizado",
"email": "juan.actualizado@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8188889999"
}

Response 200
{
"id": 1,
"nombre": "Juan Pérez Actualizado",
"email": "juan.actualizado@email.com",
"rfc": "JUAP900101ABC",
"telefono": "8188889999"
}

Response 400
{
"error": "El email no tiene un formato válido."
}

Response 404
{
"error": "Cliente no encontrado."
}

## 7.6 Eliminar cliente

DELETE /api/clientes/{id}
Este endpoint permite eliminar un cliente existente.
Response 200
{
"message": "Cliente eliminado correctamente."
}

Response 404
{
"error": "Cliente no encontrado."
}

# 8. Códigos HTTP

Códigos y significado:
200 - Solicitud procesada correctamente.
201 - Recurso creado correctamente.
400 - Error de validación o datos incorrectos.
404 - Recurso no encontrado.
500 - Error interno del servidor.

# 9. Relación con notificación - service

Aunque en la Fase 2 se implementará principalmente el servicio de clientes, el diseño contempla que ciertos eventos puedan generar notificaciones.

Eventos que podrían comunicarse con notification-service:

- Cliente creado.
- Cliente actualizado.
- Cliente eliminado.

Ejemplo de evento interno:
{
"evento": "ClienteCreado",
"cliente_id": 1,
"mensaje": "Se registró un nuevo cliente en el sistema."
}

# 10. Conclusión

El diseño de la API REST permite establecer de forma clara cómo se comunicarán los usuarios con el sistema de gestión de clientes de Sky.

Este documento define la ruta base, el modelo de datos, las validaciones, los endpoints CRUD, los ejemplos JSON de request y response, así como los códigos HTTP necesarios para implementar la aplicación funcional en la Fase 2 del proyecto.
