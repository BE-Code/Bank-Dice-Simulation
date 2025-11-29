class Player:
  def __init__(self, name, decidesToBank):
    self.name = name
    self.decidesToBank = decidesToBank
    self.score = 0
    self.hasBankedThisRound = False
    self.winCount = 0

  def startNewGame(self):
    self.score = 0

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

  def recordWin(self):
    self.winCount += 1
