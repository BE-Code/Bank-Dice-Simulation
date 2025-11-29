from player import Player

def getScoreBasedStrategies():
  strategies = []
  for i in range(0, 50):
    threshold = (i + 1) * 100
    strategies.append(Player(f"Over {threshold}", lambda score, t=threshold: score > t))
  return strategies

def getAllStrategies():
  return getScoreBasedStrategies()
