from abc import ABC, abstractmethod

class IGreetingService(ABC):
    @abstractmethod
    def generate_greeting(self, name: str) -> str:
        pass

class IHtmlPresenter(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

class IMessagePublisher(ABC):
    @abstractmethod
    def publish(self, message: str) -> bool:
        pass
