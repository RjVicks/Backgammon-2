import game
import time

class Tournament:

    def __init__(self):
        pass


    def play_m_times_n_games(self, m, n):
        for j in range(m):
            self.play_n_games(n)

    def play_n_games(self, n):
        yellow_win_count = 0
        purple_win_count = 0
        for i in range(n):
            tenth = n / 10
            is_tenth = i % tenth 
            if is_tenth == 0:
                print(f"You are {i} of the way there")
                time.sleep(3)
            winner = game.play_game()
            if winner == "Yellow Wins":
                yellow_win_count += 1
            elif winner == "Purple Wins":
                purple_win_count += 1

        with open ("tournament.txt", 'a') as file:
            file.write(f"{yellow_win_count}, {purple_win_count}")
            file.write("\n")

        print(f"number of games played {n}")
        print(f"Yellow won {yellow_win_count} games")
        print(f"Purple won {purple_win_count} games")

        print(f"Yellow Agent is Random Player")
        print(f"Purple Agent is Simple Heuristic Agent")



t = Tournament()
t.play_m_times_n_games(100, 500)
#t.play_m_times_n_games(500)
