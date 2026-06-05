# Análisis de Dominio con Domain-Driven Design

# Proyecto Fase 1 y 2– Fundamentos de DevOps

# Empresa Sky – Diseño de Arquitectura de Microservicios

# ---

# 1. Introducción

La empresa Sky se encuentra en crecimiento y necesita modernizar su infraestructura tecnológica mediante una arquitectura basada en microservicios. Para lograrlo, se aplica la metodología Domain-Driven Design (DDD), que permite analizar el negocio y dividir sus procesos en dominios y contextos delimitados para facilitar el diseño de la solución.

El objetivo de este análisis es identificar las partes principales del negocio relacionadas con la gestión de clientes, validación de datos y notificaciones, estableciendo una base sólida para el diseño de la arquitectura que será implementada en fases posteriores.

# ---

# 2. Dominio Principal

Gestión de Clientes

El dominio principal del sistema es la Gestión de Clientes, ya que la empresa Sky necesita administrar información de clientes de forma organizada, segura y escalable.

Las funciones principales de este dominio son:

- Registrar nuevos clientes
- Consultar información de clientes
- Actualizar datos de clientes
- Eliminar clientes
- Validar información capturada
- Generar notificaciones
- Registrar auditoría de cambios

# ---

# 3. Subdominios

Para organizar mejor el negocio, se identificaron los siguientes subdominios:

Subdominio 1: Administración de Datos de Clientes

Se encarga de gestionar la información principal de cada cliente dentro del sistema.

Funciones:

- Alta de clientes
- Consulta de clientes
- Modificación de clientes
- Eliminación de clientes

# ---

Subdominio 2: Validación de Datos

Se encarga de verificar que la información capturada cumpla con reglas de negocio antes de ser almacenada.

Funciones:

- Validar RFC
- Validar formato de correo electrónico
- Validar número telefónico
- Verificar campos obligatorios

# ---

Subdominio 3: Notificaciones y Auditoría

Se encarga de registrar cambios importantes y enviar avisos cuando ocurren eventos relevantes dentro del sistema.

Funciones:

- Generar notificaciones
- Registrar cambios en auditoría
- Registrar eventos importantes del negocio

# ---

# 4. Bounded Contexts (Contextos Delimitados)

Contexto de Clientes

Este contexto administra toda la lógica relacionada con los clientes.

Responsabilidades:

- Crear clientes
- Consultar clientes
- Actualizar clientes
- Eliminar clientes
- Validar información del cliente

Entidad principal:

- Cliente

# ---

Contexto de Notificaciones

Este contexto administra el envío de notificaciones y el registro de auditoría cuando ocurren cambios dentro del sistema.

Responsabilidades:

- Enviar notificaciones
- Registrar auditoría
- Registrar eventos del sistema

Entidad principal:

- Notificación

# ---

# 5. Entidades

Las entidades son objetos principales del dominio que tienen identidad propia.

Entidad: Cliente

Representa a una persona registrada dentro del sistema.

Atributos:

- id
- nombre
- RFC
- email
- teléfono
- dirección

## Ejemplo de cliente

```json
{
  "id": 1,
  "nombre": "Juan Pérez",
  "rfc": "JUAP900101ABC",
  "email": "juan@email.com",
  "telefono": "8123456789",
  "direccion": "Monterrey, Nuevo León"
}
```

# ---

# 6. Value Objects

Los Value Objects representan elementos importantes del dominio que no poseen identidad propia, pero contienen reglas de validación y comportamiento.

## RFC

Representa el Registro Federal de Contribuyentes del cliente.

Reglas:

- Debe contener 4 letras iniciales.
- Debe incluir 6 dígitos correspondientes a la fecha.
- Debe finalizar con 3 caracteres alfanuméricos.
- Ejemplo válido: JUAP900101ABC.

## Email

Representa el correo electrónico del cliente.

Reglas:

- Debe contener el símbolo @.
- Debe contener un dominio válido.
- Ejemplo válido: cliente@email.com.

## Teléfono

Representa el número telefónico del cliente.

Reglas:

- Debe contener exactamente 10 dígitos.
- No debe contener letras.
- Ejemplo válido: 8123456789.

## Dirección

Representa la ubicación del cliente.

Reglas:

- Debe contener información suficiente para identificar la ubicación.
- Puede incluir ciudad, estado y código postal.

---

# 7. Agregados

Los agregados permiten agrupar entidades y objetos relacionados bajo una misma raíz.

## Agregado Cliente

Raíz del agregado:

- Cliente

Objetos relacionados:

- RFC
- Email
- Teléfono
- Dirección

Reglas:

- No puede existir un cliente sin nombre.
- No puede existir un cliente con RFC inválido.
- No puede existir un cliente con correo electrónico inválido.
- No puede existir un cliente con teléfono inválido.

## Agregado Notificación

Raíz del agregado:

- Notificación

Objetos relacionados:

- Tipo de evento
- Mensaje
- Fecha

Reglas:

- Toda notificación debe estar asociada a un evento válido.
- Toda notificación debe registrar fecha de generación.

---

# 8. Eventos de Dominio

Los eventos de dominio representan sucesos importantes dentro del sistema.

Eventos identificados:

## ClienteCreado

Se genera cuando un cliente es registrado correctamente.

## ClienteActualizado

Se genera cuando un cliente modifica su información.

## ClienteEliminado

Se genera cuando un cliente es eliminado del sistema.

## DatosValidados

Se genera cuando los datos cumplen todas las reglas de negocio.

## NotificacionGenerada

Se genera cuando el sistema registra una notificación relacionada con una operación.

# ---

# 9. Lenguaje Ubicuo

El lenguaje ubicuo permite que todos los participantes del proyecto utilicen los mismos términos para evitar confusiones durante el desarrollo.

- Cliente: Persona registrada dentro del sistema.
- RFC: Identificador fiscal utilizado para validar clientes.
- Email: Correo electrónico de contacto del cliente.
- Teléfono: Número telefónico asociado al cliente.
- Notificación: Aviso generado por una acción importante del sistema.
- Auditoría: Registro histórico de eventos y modificaciones.
- Alta de Cliente: Proceso de registrar un nuevo cliente.
- Actualización: Modificación de información existente.
- API REST: Interfaz que permite la comunicación mediante HTTP.
- Microservicio: Servicio independiente con una responsabilidad específica.

# ---

# 10. Conclusión

La aplicación de Domain-Driven Design permitió identificar los elementos principales del negocio de Sky relacionados con la gestión de clientes. Se definieron dominios, subdominios, contextos delimitados, entidades, value objects, agregados, eventos de dominio y lenguaje ubicuo.

Esta información servirá como base para la implementación de la aplicación en la Fase 2, donde se desarrollará la API REST, las pruebas automatizadas, la integración continua y el despliegue en la nube.
