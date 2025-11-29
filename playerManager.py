class PlayerManager:
  def __init__(self, players):
    self.players = players

  def startNewGame(self):
    for player in self.players:
      player.startNewGame()

  def startNewRound(self):
    for player in self.players:
      player.startNewRound()

  def giveBankChoice(self, roundTotal):
    for player in self.players:
      player.giveBankChoice(roundTotal)

  def finishGame(self):
    winningPlayers = []
    highestScore = 0
    for player in self.players:
      if player.score > highestScore:
        highestScore = player.score
        winningPlayers = [player]
      elif player.score == highestScore:
        winningPlayers.append(player)
    for player in winningPlayers:
      player.recordWin()

    print("\nFinal scores:")
    for player in self.players:
      print(f"{player.name}: {player.score}")
    return

  def finishRun(self, gamesPerRun):
    print(f"\nRun complete: {gamesPerRun} games")
    sortedPlayers = sorted(self.players, key=lambda x: x.winCount, reverse=True)
    for player in sortedPlayers:
      print(f"{player.name}: {player.winCount / gamesPerRun * 100:.2f}% wins")
    return
