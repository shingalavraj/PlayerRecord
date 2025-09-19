import matplotlib.pyplot as plt
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"

class Player(Person, ABC):
    def __init__(self, name, age, country):
        super().__init__(name, age)  
        self.country = country
        self.country_scores = {}
        self.match_details = [] 
        self.fifties = 0  
        self.centuries = 0 

    @abstractmethod
    def add_score(self, opponent_country, runs, balls):
        pass

    def get_scores(self):
        if self.country_scores:
            scores_str = []
            for opponent_country, scores in self.country_scores.items():
                scores_str.append(f"{opponent_country}: {', '.join(map(str, scores))}")
            return '\n'.join(scores_str)
        else:
            return "No matches played against any country."
    
    def plot_scores(self, plot_type="bar"):
        countries = list(self.country_scores.keys())
        scores = []
        
        for score_list in self.country_scores.values():
            if score_list:
                scores.append(sum(score_list) / len(score_list))
            else:
                scores.append(0)
                
        plt.figure(figsize=(10, 6))
        
        if plot_type == "bar":
            plt.bar(countries, scores, color='skyblue')
            plt.title(f'{self.name} - Average Score vs Country (Bar Plot)', fontsize=14)
        elif plot_type == "line":
            plt.plot(countries, scores, marker='o', color='b', linestyle='-', linewidth=2, markersize=8)
            plt.title(f'{self.name} - Average Score vs Country (Line Plot)', fontsize=14)

        plt.xlabel('Country', fontsize=12)
        plt.ylabel('Average Score', fontsize=12)
        plt.show()

    def plot_fiftiesAndCenturies(self):
        plt.figure(figsize=(8, 5))
        plt.bar(['Fifties', 'Centuries'], [self.fifties, self.centuries], color=['black', 'blue'])
        plt.title(f'{self.name} - Fifties and Centuries', fontsize=14)
        plt.ylabel('Count', fontsize=12)
        plt.show()
    
    def average_score(self):
        total_runs = 0
        total_matches = 0
        for scores in self.country_scores.values():
            total_runs += sum(scores)
            total_matches += len(scores)
        if total_matches > 0:
            return total_runs / total_matches
        else :
            return 0

    def strike_rate(self):
   
        total_runs = 0
        total_balls = 0
        
        for scores in self.country_scores.values():
            for score in scores:
                total_runs += score  
        
        for runs, balls in self.match_details:
            total_balls += balls  
        
        if total_balls > 0:
            return (total_runs / total_balls) * 100  
        else:
            return 0  


class ConcretePlayer(Player):
    def __init__(self, name, age, country):
        super().__init__(name, age, country)

    def add_score(self, opponent_country, runs, balls):
        if opponent_country not in self.country_scores:
            self.country_scores[opponent_country] = []  
        self.country_scores[opponent_country].append(runs)
        self.match_details.append((runs, balls))
        
        if runs >= 50 and runs < 100:
            self.fifties += 1
        elif runs >= 100:
            self.centuries += 1

        print(f"Score {runs} (Runs), {balls} (Balls) added for player {self.name} ({self.country}) against {opponent_country}.")

class PlayerRecord:
    def __init__(self):
        self.players = {} 

    def add_player(self, name, age, country):
        if name not in self.players:
            new_player = ConcretePlayer(name, age, country)  
            self.players[name] = new_player
            print(f"Player {name} from {country} added successfully!")
        else:
            print(f"Player {name} already exists!")

    def add_player_score(self, name, opponent_country, runs, balls):
        if name in self.players:
            self.players[name].add_score(opponent_country, runs, balls)
        else:
            print(f"Player {name} not found!")

    def view_player(self, name):
        if name in self.players:
            player = self.players[name]
            print(f"{player}\nScores:\n{player.get_scores()}")
        else:
            print(f"Player {name} not found!")

    def view_all_players(self):
        if self.players:
            for player in self.players.values():
                print(f"{player}\nScores:\n{player.get_scores()}")
        else:
            print("No players to display.")


def user_interface():
    record = PlayerRecord()
    
    while True:
        print("---------------------------------------------")
        print("---------------------------------------------")
        print("Player Record System")
        print("1. Add a player")
        print("2. Add score for a player")
        print("3. View a player's details")
        print("4. View all players' details")
        print("5. View plot for a player")
        
        print("6. View average score of a player")
        print("7. View strike rate of a player")
        print("8. View plot of Fifties and Centuries")
        print("9. View number of Fifties and Centuries")
        print("10. Exit")
        print("---------------------------------------------")
        print("---------------------------------------------")
        
        choice = input("Enter your choice (1-10): ")
        
        if choice == '1':
            name = input("Enter player's name: ")
            age = int(input("Enter player's age: "))
            country = input("Enter player's country: ")
            record.add_player(name, age, country)
        
        elif choice == '2':
            name = input("Enter player's name: ")
                
            opponent_country = input("Enter opponent's country: ")
            runs = int(input("Enter runs scored: "))
            balls = int(input("Enter balls faced: "))
            record.add_player_score(name, opponent_country, runs, balls)
        
        elif choice == '3':
            name = input("Enter player's name: ")
            record.view_player(name)
        
        elif choice == '4':
            record.view_all_players()
        
        elif choice == '5':
            name = input("Enter player's name to see plot: ")
            if name in record.players:
                player = record.players[name]
                plot_type = input("Enter plot type (bar/line): ").lower()
                if plot_type == 'bar' or plot_type == 'line':
                    player.plot_scores(plot_type)
                else:
                    print("Invalid plot type, defaulting to bar plot.")
                    player.plot_scores("bar")
            else:
                print(f"Player {name} not found.")
        
        elif choice == '6':
            name = input("Enter player's name to see average score: ")
            if name in record.players:
                player = record.players[name]
                avg_score = player.average_score()
                print(f"{player.name}'s average score is: {avg_score}")
            else:
                print(f"Player {name} not found.")
        
        elif choice == '7':
            name = input("Enter player's name to see strike rate: ")
            if name in record.players:
                player = record.players[name]
                strike_rate = player.strike_rate()
                print(f"{player.name}'s strike rate is: {strike_rate}")
            else:
                print(f"Player {name} not found.")
        
        elif choice == '8':
            name = input("Enter player's name to see career achievements: ")
            if name in record.players:
                player = record.players[name]
                player.plot_fiftiesAndCenturies()
            else:
                print(f"Player {name} not found.")
        
        elif choice == '9':
            name = input("Enter player's name to see Fifties and Centuries: ")
            if name in record.players:
                player = record.players[name]
                print(f"{player.name} has {player.fifties} fifties and {player.centuries} centuries.")
            else:
                print(f"Player {name} not found.")
        
        elif choice == '10':
            print("Exiting the system.")
            break
        
        else:
            print("Invalid choice, please enter a number between 1 and 10.")

user_interface()
