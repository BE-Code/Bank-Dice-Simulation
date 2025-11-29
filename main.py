from pydoc import doc
import random
from player import Player
from playerManager import PlayerManager

ROUNDS_PER_GAME = 15
GAMES_PER_RUN = 25000

allStrategies = [
  Player("Over 100", lambda score: score > 100),
  Player("Over 200", lambda score: score > 200),
  Player("Over 300", lambda score: score > 300),
  Player("Over 400", lambda score: score > 400),
  Player("Over 500", lambda score: score > 500),
  Player("Over 600", lambda score: score > 600),
  Player("Over 700", lambda score: score > 700),
  Player("Over 800", lambda score: score > 800),
  Player("Over 900", lambda score: score > 900),
  Player("Over 1000", lambda score: score > 1000),
  Player("Over 1100", lambda score: score > 1100),
  Player("Over 1200", lambda score: score > 1200),
  Player("Over 1300", lambda score: score > 1300),
  Player("Over 1400", lambda score: score > 1400),
  Player("Over 1500", lambda score: score > 1500),
  Player("Over 1600", lambda score: score > 1600),
  Player("Over 1700", lambda score: score > 1700),
  Player("Over 1800", lambda score: score > 1800),
  Player("Over 1900", lambda score: score > 1900),
  Player("Over 2000", lambda score: score > 2000),
  Player("Over 2100", lambda score: score > 2100),
  Player("Over 2200", lambda score: score > 2200),
  Player("Over 2300", lambda score: score > 2300),
  Player("Over 2400", lambda score: score > 2400),
  Player("Over 2500", lambda score: score > 2500),
  Player("Over 2600", lambda score: score > 2600),
  Player("Over 2700", lambda score: score > 2700),
  Player("Over 2800", lambda score: score > 2800),
  Player("Over 2900", lambda score: score > 2900),
  Player("Over 3000", lambda score: score > 3000),
  Player("Over 3100", lambda score: score > 3100),
  Player("Over 3200", lambda score: score > 3200),
  Player("Over 3300", lambda score: score > 3300),
  Player("Over 3400", lambda score: score > 3400),
  Player("Over 3500", lambda score: score > 3500),
  Player("Over 3600", lambda score: score > 3600),
  Player("Over 3700", lambda score: score > 3700),
  Player("Over 3800", lambda score: score > 3800),
  Player("Over 3900", lambda score: score > 3900),
  Player("Over 4000", lambda score: score > 4000),
  Player("Over 4100", lambda score: score > 4100),
  Player("Over 4200", lambda score: score > 4200),
  Player("Over 4300", lambda score: score > 4300),
  Player("Over 4400", lambda score: score > 4400),
  Player("Over 4500", lambda score: score > 4500),
  Player("Over 4600", lambda score: score > 4600),
  Player("Over 4700", lambda score: score > 4700),
  Player("Over 4800", lambda score: score > 4800),
  Player("Over 4900", lambda score: score > 4900),
  Player("Over 5000", lambda score: score > 5000),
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
  # print("\nStarting round")
  playerManager.startNewRound()
  totalScore = 0
  turnNumber = 1
  while totalScore is not None:
    totalScore = turn(totalScore, turnNumber)
    # print(f"Turn {turnNumber}: {totalScore}")
    playerManager.giveBankChoice(totalScore)
    turnNumber += 1

def game(playerManager):
  # print("\nStarting game")
  playerManager.startNewGame()

  for _ in range(ROUNDS_PER_GAME):
    round(playerManager)

  playerManager.finishGame()

def main():
  playerManager = PlayerManager(allStrategies)
  for i in range(GAMES_PER_RUN):
    game(playerManager)
    print(f"\rProgress: {(i+1)/GAMES_PER_RUN*100:.1f}%", end='', flush=True)
  print()

  playerManager.finishRun(GAMES_PER_RUN)

main()
