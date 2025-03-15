# Parent class Games
class Games:
     def __init__(self,name,time,country):
          # Initializing attributes for the game
          self.name = name
          self.time = time
          self.country = country
     def details(self):
           # Prints the game details
          print(f"gamename: {self.name} gametime: {self.time} gamecountry: {self.country}")

   
class Netball(Games):
     def moves_involved(self):
          # Method specific to Netball
          print("jumping up")
# Creating an object of Netball class
netball = Netball("netball","60mins", "India")
netball.details() # Calls details() from Games
netball.moves_involved()# Calls moves_involved() from Netball
# Child class Football inherits from Netball
class Football(Netball):
      def how_is_it_played(self):
        # Method specific to Football   
          print("involves team work")
          
football = Football("football", "90mins", "Brazil")
football.details()# From Games
football.moves_involved() # From Netball
football.how_is_it_played()# From Football
# Child class Rugby inherits from Football
class Rugby(Football):
     def what_it_involves(self):
          print("watching moves")
rugby = Rugby("rugby", "60mins", "America")
rugby.details() # From Games
rugby.moves_involved()# From Netball
rugby.how_is_it_played() # From Football
rugby.what_it_involves() # From Rugby

class Tennis(Rugby):
     def who_plays_it(self):
           # Method specific to Tennis
          print("Rich people")
tennis = Tennis("tennis", "50mins", "Argentina")
tennis.details()# From Football
tennis.moves_involved() # From Netball
tennis.how_is_it_played() # From Football
tennis.what_it_involves()# From Rugby
tennis.who_plays_it()# From Tennis
