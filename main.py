from pydoc import doc
import random

ROUNDS_PER_GAME = 15

class Player:
  def __init__(self, name, decidesToBank):
    self.name = name
    self.decidesToBank = decidesToBank
    self.score = 0
    self.hasBankedThisRound = False

  def startNewRound(self):
    self.hasBankedThisRound = False

  def giveBankChoice(self, roundTotal):
    if self.hasBankedThisRound:
      return
    if roundTotal is None:
      print(f"{self.name} failed")
      return
    if not self.decidesToBank(roundTotal):
      return

    self.hasBankedThisRound = True
    self.score += roundTotal
    print(f"\"{self.name}\" banks {roundTotal} and now has {self.score}")
    return

allStrategies = [
  Player("Over 100", lambda score: score > 100),
]

def turn(currentScore, turnNumber):
  rollA = random.randint(1, 6)
  rollB = random.randint(1, 6)

  diceTotal = rollA + rollB
  doubles = rollA == rollB

  if turnNumber <= 3:
    if diceTotal == 7:
      newScore = currentScore + 70
    else:
      newScore = currentScore + diceTotal
  else:
    if doubles:
      newScore = currentScore * 2
    elif diceTotal == 7:
      newScore = None
    else:
      newScore = currentScore + diceTotal

  # print(f"Roll:  {rollA} {rollB}")
  return newScore

def round(players):
  print("\nStarting round")
  for player in players:
    player.startNewRound()
  totalScore = 0
  turnNumber = 1
  while totalScore is not None:
    totalScore = turn(totalScore, turnNumber)
    print(f"Turn {turnNumber}: {totalScore}")
    for player in players:
      player.giveBankChoice(totalScore)
    turnNumber += 1

def main():
  for i in range(ROUNDS_PER_GAME):
    round(allStrategies)

  print("\nFinal scores:")
  for player in allStrategies:
    print(f"{player.name}: {player.score}")

main()