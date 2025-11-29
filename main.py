from pydoc import doc
import random
from player import Player
from playerManager import PlayerManager

ROUNDS_PER_GAME = 15
GAMES_PER_RUN = 5000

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

def round(playerManager):
  print("\nStarting round")
  playerManager.startNewRound()
  totalScore = 0
  turnNumber = 1
  while totalScore is not None:
    totalScore = turn(totalScore, turnNumber)
    print(f"Turn {turnNumber}: {totalScore}")
    playerManager.giveBankChoice(totalScore)
    turnNumber += 1

def game(playerManager):
  print("\nStarting game")
  playerManager.startNewGame()

  for _ in range(ROUNDS_PER_GAME):
    round(playerManager)

  playerManager.finishGame()

def main():
  playerManager = PlayerManager(allStrategies)
  for _ in range(GAMES_PER_RUN):
    game(playerManager)

  playerManager.finishRun(GAMES_PER_RUN)

main()
