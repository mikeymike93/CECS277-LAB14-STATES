import state
import asleep
import playing

class Eating(state.State):
    """
    Represents the behavior of the puppy while it is eating.
    """

    def feed(self, puppy):
        """
        Feed the puppy and return its reaction
        """
        # increment the number of times the puppy has been fed
        puppy.inc_feeds()
        reaction = "The puppy continues to eat as you add another scoop of kibble to its bowl."

        # if the puppy has eaten three times, put it back to sleep
        if puppy.feeds >= 3:
            puppy.change_state(asleep.Asleep())
            puppy.reset()
            reaction += "\nThe puppy ate so much it fell asleep!"

        return reaction

    def play(self, puppy):
        """
        Change the puppy to the playing state and return its reaction
        """
        # increment the plays and change the state to playing
        puppy.inc_plays()
        puppy.change_state(playing.Playing())

        return "The puppy looks up from its food and chases the ball you threw."