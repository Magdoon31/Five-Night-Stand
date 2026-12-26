import random
from lib import sfx_manager as sfx

def girl_try_movement(girl_AI,height,nightmare):
    rnd = random.random()
    move_chance = (girl_AI / 100) ** 1.5 * 0.01333
    if rnd < move_chance:
        sfx.play("psst")
        # w Nightmare dziewczyna zawsze jest cala na ekranie (y = pos*2, wysokosc obrazka = height*0.1)
        return "You", random.randint(1,int(height*0.45) if nightmare else height//2)
    else:
        return "C", 0
    
def girl_try_sabotage(girl_AI, nightmare, scan_timer):
    if nightmare:
        # staly czas na klikniecie, bez losowania
        sfx.play("girl_laugh")
        return 1080, True
    rnd = random.randint(1,3)
    if rnd == 1:
        sfx.play("girl_laugh")
        return 1380, False
    else:
        return scan_timer, False