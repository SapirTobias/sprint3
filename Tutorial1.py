"""
This is an example for a bot.
"""


def do_turn(game):
    """
    Makes the bot run a single turn.

    :param game: The current game state.
    :type game: PirateGame
    """
    # Get one of my pirates.
    pirate = game.get_my_living_pirates()[0]
    pirate1=game.get_my_living_pirates()[1]
    
    # Try to push, if you didn't - take the capsule and go to the mothership.
    if not try_push(pirate, game):
        # If the pirate doesn't have a capsule, go and get it!
        if pirate.capsule is None:
            capsule = game.get_my_capsule()
            pirate.sail(capsule)
        # Else, go to my mothership.
        else:
            mothership = game.get_my_mothership()
            # Go towards the mothership.
            pirate.sail(mothership)
            pirate1.sail(mothership)


def try_push(pirate, game):
    """
    Makes the pirate try to push an enemy pirate. Returns True if it did.

    :param pirate: The pushing pirate.
    :type pirate: Pirate
    :param game: The current game state.
    :type game: PirateGame
    :return: True if the pirate pushed.
    :rtype: bool
    """
    # Go over all enemies.
    for enemy in game.get_enemy_living_pirates():
        # Check if the pirate can push the enemy.
        if pirate.can_push(enemy):
            # Push enemy!
            pirate.push(enemy, enemy.initial_location)
            # Print a message.
            print ('pirate', pirate, 'pushes', enemy, 'towards', enemy.initial_location)
            # Did push.
            return True

    # Didn't push.
    return False
