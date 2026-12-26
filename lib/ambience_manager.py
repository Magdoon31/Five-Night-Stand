import random, pygame

# O ile procent czesciej graja dzwieki tla (0 = tak jak dawniej, 900 = 10 razy czesciej)
# Nie dotyczy skrzypienia drzwi - ono ma boosted=False
AMBIENCE_BOOST = 900

BASE_CHANCE = 1 / 2000  # szansa kazdego dzwieku na jedno losowanie
ROLL_DELAY = 100        # co ile klatek jest losowanie


class AmbienceSound:
    """Jeden dzwiek tla (moze miec kilka wersji pliku)."""

    def __init__(self, files, only_cam=False, boosted=True):
        self.sounds = [pygame.mixer.Sound(file) for file in files]
        self.only_cam = only_cam
        self.boosted = boosted

    def chance(self):
        if self.boosted:
            return BASE_CHANCE * (1 + AMBIENCE_BOOST / 100)
        return BASE_CHANCE


class AmbienceManager:
    """Losuje dzwieki tla w trakcie nocy. Naraz gra tylko jeden."""

    def __init__(self, ambience_sounds):
        self.ambience_sounds = ambience_sounds
        self.timer = 0
        self.playing = None

    def update(self, CamON):
        self.timer += 1
        if self.timer < ROLL_DELAY:
            return
        self.timer = 0
        if self.playing and self.playing.get_num_channels() > 0:
            return
        rnd = random.random()
        for ambience in self.ambience_sounds:
            if rnd < ambience.chance():
                if CamON or not ambience.only_cam:
                    self.playing = random.choice(ambience.sounds)
                    self.playing.play()
                return
            rnd -= ambience.chance()

    def set_volume(self, volume):
        for ambience in self.ambience_sounds:
            for sound in ambience.sounds:
                sound.set_volume(volume)

    def stop(self):
        for ambience in self.ambience_sounds:
            for sound in ambience.sounds:
                sound.stop()
        self.playing = None
