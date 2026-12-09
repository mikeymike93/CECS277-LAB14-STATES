import state
import asleep


class Playing(state.State):
    """
    Represents the behavior of the puppy while it is playing.
    """

    def feed(self, puppy):
        """
        Return the puppy's reaction to being fed while playing
        """
        # the puppy ignores food while it is playing
        return "The puppy is too busy playing with the ball to eat right now."

    def play(self, puppy):
        """
        Play with the puppy and return its reaction
        """
        # increment the number of times the puppy has played
        puppy.inc_plays()
        reaction = "You throw the ball again and the puppy excitedly chases it."

        # if the puppy has played three times, put it back to sleep
        if puppy.plays >= 3:
            puppy.change_state(asleep.Asleep())
            puppy.reset()
            reaction += "\nThe puppy played so much it fell asleep!"

        return reaction