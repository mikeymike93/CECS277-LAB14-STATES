import state
import eating

class Asleep(state.State):
    """
    Represetns the behavior of the puppy while it is asleep
    """

    def feed(self, puppy):
        """
        wake the puppy up and return its reaction to being fed
        """
        # increment the feeds and change the state to eating 
        puppy.inc_feeds()
        puppy.change_state(eating.Eating())
        
        return "The puppy wakes up and comes running to eat."
    def play(self, puppy):
        """
        Return the puppys reaction to playing while asleep
        """
        # the puppy remains asleep when a ball is thrown
        return "The puppy is asleep. It doesn't want to play right now."