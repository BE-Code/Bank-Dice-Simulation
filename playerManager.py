class PlayerManager:
  def __init__(self, players):
    self.players = players

  def startNewGame(self):
    for player in self.players:
      player.startNewGame()

  def startNewRound(self):
    for player in self.players:
      player.startNewRound()

  def giveBankChoice(self, roundTotal, turnNumber):
    for player in self.players:
      player.giveBankChoice(roundTotal, turnNumber)

  def finishGame(self):
    winningPlayers = []
    highestScore = 0
    for player in self.players:
      if player.score > highestScore:
        highestScore = player.score
        winningPlayers = [player]
      elif player.score == highestScore:
        winningPlayers.append(player)
    for player in self.players:
      player.finishGame(player in winningPlayers)

    # print("\nFinal scores:")
    # for player in self.players:
    #   print(f"{player.name}: {player.score}")
    return

  def finishRun(self, gamesPerRun):
    print(f"\nRun complete: {gamesPerRun} games")
    for player in self.players:
      player.finishRun()

    # print("\nPlayers by win count:")
    # playersByWinCount = sorted(self.players, key=lambda x: x.winCount, reverse=True)
    # for player in playersByWinCount:
    #   print(f"{player.name}: {player.winCount / gamesPerRun * 100:.2f}% wins")

    print("\nPlayers by median score:")
    playersByMedianScore = sorted(self.players, key=lambda x: x.medianScore, reverse=True)
    for player in playersByMedianScore:
      print(f"{player.name}: {player.medianScore:.2f}")
    return
