import asleep

class Puppy:
    """
    Represetns a puppy that can be fed or played with.

    Attributes:
        _state(State): The current state of the puppy
        _feeds(int): The number of times the puppy has been fed
        _plays(int): the number of times the puppy has played
    """

    def __init__(self):
        """
        Initialize the puppys state and counters
        """
        # the puppy starts in the asleep state
        self._state = asleep.Asleep()

        #initialize the number of feeds and plays
        self._feeds = 0
        self._plays = 0

    @property
    def feeds(self):
        """
        Return the number of times the puppy has been fed
        """
        return self._feeds
    @property
    def plays(self):
        """
        Return the number of times the puppy has played
        """
        return self._plays
    
    def change_state(self, new_state):
        """
        change the puppys current state to the new state
        """
        self._state = new_state
    
    def throw_ball(self):
        """
        Return the puppys reaction to playing
        """
        # call the play method of the current state
        return self._state.play(self)
    
    def give_food(self):
        """
        Return the puppy's reaction to being fed
        """
        #call the feed method of the current state
        return self._state.feed(self)
    
    def inc_feeds(self):
        """
        Increment the number of time sthe puppy has been fed
        """
        self._feeds += 1
    
    def inc_plays(self):
        """
        Increment the number of times the puppy has played
        """
        self._plays += 1
    
    def reset(self):
        """
        Reset the number of feeds and plays back to zero
        """
        self._feeds = 0
        self._plays = 0
    