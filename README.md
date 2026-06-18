# Serverless Hello con Interfaz Web y RabbitMQ

Este es un proyecto universitario de **Diseño y Arquitectura de Software** que implementa una arquitectura serverless en Azure Functions con Python utilizando el modelo de programación V1. El sistema ofrece un endpoint de saludo (`/api/hello`), una interfaz web responsiva y moderna en la raíz (`/`), e integración con un gestor de colas **RabbitMQ** para registrar eventos en la cola.

---

## 🛠️ Arquitectura y Principios SOLID

El proyecto se diseñó aplicando los principios **SOLID** para garantizar la mantenibilidad, escalabilidad y legibilidad del código, separando la infraestructura de la lógica de dominio.

### Estructura de Carpetas

```
serverless-hello/
├── hello/
│   ├── __init__.py           # Controlador: Manejador del trigger HTTP para la API
│   └── function.json         # Configuración del endpoint (Route: api/hello)
├── ui/
│   ├── __init__.py           # Controlador: Manejador del trigger HTTP para servir la web
│   └── function.json         # Configuración del endpoint (Route: "")
├── shared/                   # Capa de Dominio y Servicios (Lógica Compartida)
│   ├── __init__.py           
│   ├── interfaces.py         # Abstracciones e interfaces (DIP & ISP)
│   ├── services.py           # Servicio de lógica de negocio (GreetingService - SRP)
│   ├── presenters.py         # Presentador de vistas (WebHtmlPresenter - SRP)
│   └── publishers.py         # Publicador de eventos (RabbitMqPublisher y LoggerPublisher)
├── host.json                 # Configuración de hosting de Azure Functions (routePrefix personalizado)
├── local.settings.json       # Variables de entorno locales
├── requirements.txt          # Dependencias de Python (azure-functions, pika)
└── README.md                 # Documentación del proyecto
```

### Alineación SOLID
- **S (Single Responsibility Principle)**: Cada clase tiene una única responsabilidad. `GreetingService` procesa lógica de saludos; `WebHtmlPresenter` maneja plantillas e interfaz de usuario; `RabbitMqPublisher` gestiona la conexión con la cola.
- **O (Open/Closed Principle)**: Los publicadores de mensajes y presentadores se basan en interfaces. Si requerimos cambiar RabbitMQ por Azure Service Bus, o la UI HTML por JSON-LD, podemos extender las interfaces agregando nuevas clases sin modificar el código de los disparadores HTTP.
- **L (Liskov Substitution Principle)**: Todas las implementaciones de `IMessagePublisher` (`RabbitMqPublisher` y `LoggerPublisher`) se pueden usar indistintamente sin alterar la corrección del sistema.
- **I (Interface Segregation Principle)**: Las interfaces son específicas y granulares (`IGreetingService`, `IHtmlPresenter`, `IMessagePublisher`). Ningún componente depende de métodos que no utiliza.
- **D (Dependency Inversion Principle)**: Los disparadores de Azure Functions (código de infraestructura de alto nivel) dependen de las abstracciones de interfaces definidas en `shared.interfaces` en lugar de acoplarse directamente a las implementaciones concretas.

---

## ⚙️ Configuración de Variables de Entorno

El sistema requiere las siguientes variables de configuración en `local.settings.json` o en la configuración de la Function App en Azure:

| Variable | Descripción | Valor por Defecto |
| :--- | :--- | :--- |
| `RABBITMQ_HOST` | Host del servidor RabbitMQ | `localhost` |
| `RABBITMQ_PORT` | Puerto de conexión a RabbitMQ | `5672` |
| `RABBITMQ_USER` | Usuario personalizado (no default) | `udla_admin` |
| `RABBITMQ_PASSWORD` | Contraseña para el usuario | `UDLA_secure_password_2026` |
| `RABBITMQ_QUEUE` | Cola destino del evento | `hello_greetings` |

> 💡 **Resiliencia**: Si RabbitMQ no está disponible o las credenciales no están configuradas, el sistema registrará la advertencia y utilizará de manera automática el fallback `LoggerPublisher` para evitar la interrupción del servicio del API.

---

## 🚀 Instalación y Ejecución Local

1. **Clonar e Instalar Dependencias**:
   Instala las dependencias del proyecto desde la terminal:
   ```bash
   pip install -r requirements.txt
   ```

2. **Ejecutar Localmente**:
   Inicia Azure Functions Core Tools:
   ```bash
   func start
   ```

3. **Endpoints Disponibles**:
   - **Frontend (Interfaz)**: [http://localhost:7071/](http://localhost:7071/)
   - **API (Get Saludo)**: [http://localhost:7071/api/hello?msj=Nombre](http://localhost:7071/api/hello?msj=Nombre)

---

## ☁️ Despliegue en Azure

Para desplegar a la Function App asignada:
```bash
func azure functionapp publish practicerg-functions-designofsowtware
```

Asegúrate de agregar las variables de entorno de RabbitMQ (`RABBITMQ_HOST`, `RABBITMQ_PORT`, `RABBITMQ_USER`, `RABBITMQ_PASSWORD`, `RABBITMQ_QUEUE`) en la sección **Settings > Configuration** en Azure Portal para tu Function App.
