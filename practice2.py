import random
class SnakeLadder:
    def __init__(self,grid):
        self.players=[{
            "Name":"Player1",
            "RollHistory":[],
            "PositionHistory":[0],
            "Winner":0
        },
            {
                "Name": "Player2",
                "RollHistory": [],
                "PositionHistory": [0],
                "Winner": 0
            },
            {
                "Name": "Player3",
                "RollHistory": [],
                "PositionHistory": [0],
                "Winner": 0
            },
            {
                "Name": "Player4",
                "RollHistory": [],
                "PositionHistory": [0],
                "Winner": 0
            }
            ]
        self.grid=grid
    def rolldice(self):
        return random.randint(1,6)
    def moveplayer(self,player):
        roll=self.rolldice()
        player["RollHistory"].append(roll)
        currentpos=player["PositionHistory"][len(player["PositionHistory"])-1]
        nextpos=currentpos+roll
        if (nextpos > self.grid * self.grid):
            player["PositionHistory"].append(currentpos)
        elif(nextpos==self.grid * self.grid):
            player["PositionHistory"].append(nextpos)
            player["Winner"]=1
            return
        else:
            player["PositionHistory"].append(nextpos)

    def play(self):
        while True:
            for player in self.players:
                self.moveplayer(player)
                if(player["Winner"]==1):
                    print(f"{self.players}")
                    return

grid=int(input("Enter the grid size: "))
game = SnakeLadder(grid)
game.play()
