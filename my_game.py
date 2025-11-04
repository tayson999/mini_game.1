import random
import time

def connection_game(username, max_tries, priority):
    print(f"Connect to {username}, {priority} ")
    time.sleep(1)

    for attempt in range(1, max_tries + 1):
        time.sleep(0.5)

        success_chance = random.randint(1, 100)
        if success_chance <= priority:
            print("Connection successfull")
            break
        else:
            print("Trouble with connection, we will try again")
            time.sleep(0.8)
    else:
        print("All attempts have been used. Connection not possible")




connection_game(username="oleg", max_tries=5, priority=60)