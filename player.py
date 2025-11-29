import statistics

class Player:
  def __init__(self, name, decidesToBank):
    self.name = name
    self.decidesToBank = decidesToBank
    self.score = 0
    self.hasBankedThisRound = False
    self.winCount = 0
    self.scoreHistory = []

  def startNewGame(self):
    self.score = 0

  def startNewRound(self):
    self.hasBankedThisRound = False

  def giveBankChoice(self, roundTotal, turnNumber):
    if self.hasBankedThisRound:
      return
    if roundTotal is None:
      # print(f"{self.name} failed")
      return
    if not self.decidesToBank(roundTotal, turnNumber):
      return

    self.hasBankedThisRound = True
    self.score += roundTotal
    # print(f"\"{self.name}\" banks {roundTotal} and now has {self.score}")
    return

  def finishGame(self, wasWinner):
    if wasWinner:
      self.winCount += 1
    self.scoreHistory.append(self.score)

  def finishRun(self):
    self.medianScore = statistics.median(self.scoreHistory)
