from abc import abstractmethod, ABC
class Connection(ABC):
    @abstractmethod
    def conecta(self):
        pass

    @abstractmethod
    def execute_query(self, query):
        pass

class ConnectionFactory(ABC):
    @abstractmethod
    def create_connection(self) -> Connection:
        pass
