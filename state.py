from abc import ABC, abstractmethod

class State(ABC):
    """
    Abstract class that defines the behaviors for each puppy state.
    """

    @abstractmethod
    def feed(self, puppy):
        """
        Return the puppy's reaction to being fed
        """
        pass
    
    @abstractmethod
    def play(self, puppy):
        """
        Return the puppys reaction to a thrown ball
        """
        pass
    
