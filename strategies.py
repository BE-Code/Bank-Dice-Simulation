from player import Player
import random

def getScoreBasedStrategies():
  strategies = []
  for i in range(0, 50):
    threshold = (i + 1) * 100
    strategies.append(Player(f"Over {threshold}", lambda score, turnNumber, t=threshold: score > t))
  return strategies

def getRandomStrategies():
  strategies = []
  for i in range(0, 10):
    strategies.append(Player(f"Random {i*10}%", lambda score, turnNumber, p=i*0.1: random.random() < p))
  return strategies

def getTurnBasedStrategies():
  strategies = []
  for i in range(0, 20):
    strategies.append(Player(f"Unsafe Turn {i+1}", lambda score, turnNumber, t=i+1: turnNumber == (t + 3)))
  return strategies

def getAllStrategies():
  return getScoreBasedStrategies() + getRandomStrategies() + getTurnBasedStrategies()
