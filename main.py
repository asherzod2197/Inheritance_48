# 48. O‘yin ballari

class GameScore:
    def __init__(self, game_type, score):
        self.game_type = game_type    # "Individual", "Jamoaviy" va h.k.
        self.score = score            # ball

    def get_score(self):
        """O‘yin balli"""
        return self.score

    def __str__(self):
        return f"{self.game_type:14} | {self.score:6}"


# -----------------------------------------------
# Voris sinflar (emoji va chiroyli chiqish)
# -----------------------------------------------

class SoloGame(GameScore):
    def __str__(self):
        return f"🎮 {self.game_type:12} → {self.score:4} ball"


class TeamGame(GameScore):
    def __str__(self):
        return f"👥 {self.game_type:12} → {self.score:4} ball"


# --------------------------------------------------
# O‘yin ballarini chiqarish
# --------------------------------------------------

def show_game_scores(games):
    print("\n" + "═" * 55)
    print("       O‘YIN BALLARI — UMUMIY HISOB       ".center(55))
    print("═" * 55)
    print("O‘yin turi              Ball")
    print("─" * 55)

    total_score = 0

    for game in games:
        print(game)
        total_score += game.get_score()

    print("─" * 55)
    print(f"JAMI BALLAR:                          {total_score:6}")
    print("═" * 55 + "\n")


# Test ma'lumotlari
oyinlar = [
    SoloGame("Individual (speedrun)", 120),
    TeamGame("Jamoaviy (relay)", 180),
    SoloGame("Individual (puzzle)", 95),
    TeamGame("Jamoaviy (battle royale)", 250),
    SoloGame("Individual (racing)", 140),
]

show_game_scores(oyinlar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol o‘yinlaringiz:\n")
misol_oyinlar = [
    SoloGame("Individual", 100),
    TeamGame("Jamoaviy", 150),
]

show_game_scores(misol_oyinlar)
