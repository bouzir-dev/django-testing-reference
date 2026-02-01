from abc import ABC, abstractmethod


class ExternalService(ABC):
    @abstractmethod
    def execute(self, payload: dict) -> dict:
        pass


class DefaultExternalService(ExternalService):
    def execute(self, payload: dict) -> dict:
        return {
            "status": "ok",
            "result": payload,
        }
