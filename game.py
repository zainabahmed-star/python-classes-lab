class Character():
    def __init__(self, name, health=0, level= 0):
        self.name = name
        self.health = health
        self.level = level 

    def __str__(self):
        return f'{self.name} | health: {self.health} | level: {self.level}'

    def takeDamage(self, amount): 
        self.health -= amount 
        print (f'{self.name} takes {amount} damage. Remaining health: {self.health}')

class Warrior(Character):
    def __init__(self, name, health=100, level=4):
        Character.__init__(self, name, health, level)

    def attack(self, target):
        damage = self.level * 5
        target.takeDamage(damage)
        print(f'{self.name} attacks {target.name} for {damage} damage!')

laly = Warrior('Laly', 100, 2)
zozo = Character('Zozo', 100, 4)

print(laly)
print(zozo)

result = laly.takeDamage(50)
result = zozo.takeDamage(40)

laly.attack(zozo)


print(result)



