# Serverless Hello with Web UI and RabbitMQ Integration

This is a **Software Design & Architecture** university project implementing a serverless architecture in Azure Functions with Python using the V1 Programming Model. The system features a greeting API endpoint (`/api/hello`), a responsive and modern web-based UI served at the root (`/`), and integration with a **RabbitMQ** queue manager to publish greeting events.

---

## 🛠️ Architecture & SOLID Principles

The project has been structured applying the **SOLID** design principles to ensure code maintainability, clean decoupling of infrastructure, and overall scalability.

### Folder Structure

```
serverless-hello/
├── hello/
│   ├── __init__.py           # Controller: HTTP API Trigger Handler
│   └── function.json         # Binding Configuration (Route: api/hello)
├── ui/
│   ├── __init__.py           # Controller: HTTP UI Trigger Handler (Serves Web App)
│   └── function.json         # Binding Configuration (Route: "")
├── shared/                   # Domain & Core Logic Layer (Shared Package)
│   ├── __init__.py           
│   ├── interfaces.py         # Abstractions and contracts (DIP & ISP)
│   ├── services.py           # Domain Services: GreetingService (SRP)
│   ├── presenters.py         # Presenter Services: WebHtmlPresenter (SRP)
│   └── publishers.py         # Infrastructure: RabbitMqPublisher & LoggerPublisher
├── host.json                 # Azure Functions Host Settings (custom routePrefix)
├── local.settings.json       # Local environment settings
├── .env                      # Local credentials (ignored from Git)
├── requirements.txt          # Python dependencies (azure-functions, pika)
└── README.md                 # Project Documentation
```

### SOLID Design Alignment
- **S (Single Responsibility Principle)**: Classes are divided by clear responsibilities. `GreetingService` deals exclusively with message compilation; `WebHtmlPresenter` manages HTML styling and template delivery; `RabbitMqPublisher` manages the messaging broker connection.
- **O (Open/Closed Principle)**: Messaging publishers and presenters implement abstract interfaces. Swapping RabbitMQ for Azure Service Bus or replacing the HTML view with a desktop UI can be achieved by implementing new classes without modifying the HTTP trigger code.
- **L (Liskov Substitution Principle)**: Any implementation of `IMessagePublisher` (`RabbitMqPublisher` or `LoggerPublisher`) can be used interchangeably in the controller without breaking the program's correctness.
- **I (Interface Segregation Principle)**: Contracts are focused and granular (`IGreetingService`, `IHtmlPresenter`, `IMessagePublisher`). Clients do not depend on methods they do not consume.
- **D (Dependency Inversion Principle)**: Azure Trigger controllers (high-level infrastructure details) depend entirely on abstractions defined in `shared.interfaces` rather than concrete implementations.

---

## ⚙️ Environment Variables & Credentials

The system manages external configurations using environment variables. These are defined locally in `.env` (or `local.settings.json`) and via Application Settings in Azure Portal:

| Variable | Description | Default Value |
| :--- | :--- | :--- |
| `RABBITMQ_HOST` | Host of the RabbitMQ server | `localhost` |
| `RABBITMQ_PORT` | Connection port | `5672` |
| `RABBITMQ_USER` | Custom username (non-default) | `udla_admin` |
| `RABBITMQ_PASSWORD` | Secured connection password | `UDLA_secure_password_2026` |
| `RABBITMQ_QUEUE` | Target queue name | `hello_greetings` |

> 💡 **Resilience & Fallback**: If the RabbitMQ server is offline or not configured, the application logs the warning and dynamically switches to the `LoggerPublisher` fallback. This keeps the HTTP endpoint active with `200 OK` responses rather than causing server errors (HTTP 500) for clients.

---

## 🚀 Installation & Local Running

1. **Install Dependencies**:
   Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   Start the Azure Functions Core Tools:
   ```bash
   func start
   ```

3. **Available Endpoints**:
   - **Frontend (Web Sandbox)**: [http://localhost:7071/](http://localhost:7071/)
   - **API Endpoint**: [http://localhost:7071/api/hello?msj=Name](http://localhost:7071/api/hello?msj=Name)

---

## ☁️ Deployment

Deploy to the allocated Azure Function App:
```bash
func azure functionapp publish practicerg-functions-designofsowtware
```

Make sure to add the required RabbitMQ settings (`RABBITMQ_HOST`, `RABBITMQ_PORT`, `RABBITMQ_USER`, `RABBITMQ_PASSWORD`, `RABBITMQ_QUEUE`) in your Function App's **Settings > Configuration** tab in Azure Portal.
