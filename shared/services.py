from shared.interfaces import IGreetingService

class GreetingService(IGreetingService):
    def generate_greeting(self, name: str) -> str:
        if not name:
            raise ValueError("El nombre no puede estar vacío.")
        return f"Hola {name} desde función serverless"
