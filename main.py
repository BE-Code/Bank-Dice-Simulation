from pydoc import doc
import random

ROUNDS_PER_GAME = 15

class Player:
  def __init__(self, name, decidesToBank):
    self.name = name
    self.decidesToBank = decidesToBank
    self.score = 0
    self.hasBankedThisRound = False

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

  print(f"Roll:  {rollA} {rollB}")
  return newScore

def round(players):
  print("\nStarting round")
  for player in players:
    player.hasBankedThisRound = False
  totalScore = 0
  turnNumber = 1
  while totalScore is not None:
    totalScore = turn(totalScore, turnNumber)
    print(f"Turn {turnNumber}: {totalScore}")
    for player in players:
      if (totalScore is not None and
          not player.hasBankedThisRound and
          player.decidesToBank(totalScore)):
        player.hasBankedThisRound = True
        player.score += totalScore
        print(f"{player.name} banks {totalScore} and now has {player.score}")
    turnNumber += 1

  for player in players:
    if not player.hasBankedThisRound:
      print(f"{player.name} failed")

def main():
  for i in range(ROUNDS_PER_GAME):
    round(allStrategies)

  print("\n\nFinal scores:")
  for player in allStrategies:
    print(f"{player.name}: {player.score}")

main()