import math, wrap, random


def _ydar_gol(kakie_vorota):
    if kakie_vorota == vorota2:
        mesto_ydara_x = random.randint(400, 490)
        mesto_ydara_y = random.randint(0, 20)
        wrap.actions.move_to(mach, mesto_ydara_x, mesto_ydara_y)
    elif kakie_vorota == vorota1:
        mesto_ydara_x = random.randint(400, 490)
        mesto_ydara_y = random.randint(680, 700)
        wrap.actions.move_to(mach, mesto_ydara_x, mesto_ydara_y)


def _ydar_promax(kakie_vorota):
    mesto_ydara_x = random.choice([random.randint(600, 750), random.randint(200, 400)])
    if kakie_vorota == vorota2:
        mesto_ydara_y = random.randint(0, 20)
    else:
        mesto_ydara_y = random.randint(680, 700)
    wrap.actions.move_to(mach, mesto_ydara_x, mesto_ydara_y)


def distance_to_mach(kto):
    ym = wrap.sprite.get_y(mach)
    yi = wrap.sprite.get_y(kto)
    xm = wrap.sprite.get_x(mach)
    xi1 = wrap.sprite.get_x(kto)
    distance = math.dist([xm, ym], [xi1, yi])
    return distance


def razvorot_vlevo(kto):
    reverse = wrap.sprite.get_reverse_x(kto)
    if not reverse:
        wrap.sprite.set_reverse_x(kto, True)
        x, y = tochka_macha_sleva(kto)
        wrap.actions.move_to(mach, x, y)


def razvorot_vpravo(kto):
    reverse = wrap.sprite.get_reverse_x(kto)
    if reverse:
        wrap.sprite.set_reverse_x(kto, False)
        x, y = tochka_macha_sprava(kto)
        wrap.actions.move_to(mach, x, y)


def tochka_macha_sprava(kto):
    pol_shirini = wrap.sprite.get_width(mach) / 2
    y_rez = wrap.sprite.get_bottom(kto)
    storona = wrap.sprite.get_right(kto)
    x_rez = storona + pol_shirini
    return [x_rez, y_rez]


def tochka_macha_sleva(kto):
    pol_shirini = wrap.sprite.get_width(mach) / 2
    y_rez = wrap.sprite.get_bottom(kto)
    storona = wrap.sprite.get_left(kto)
    x_rez = storona - pol_shirini
    return [x_rez, y_rez]


def vichislenie(kto, komy):
    x1 = wrap.sprite.get_x(kto)
    x2 = wrap.sprite.get_x(komy)
    if x1 > x2:
        return tochka_macha_sprava(komy)
    else:
        return tochka_macha_sleva(komy)


def k_miachy(igrok):
    x = wrap.sprite.get_x(mach)
    centry = wrap.sprite.get_centery(mach)
    get_bottom1 = wrap.sprite.get_bottom(igrok)
    polozeniey = centry - get_bottom1
    if x < wrap.sprite.get_x(igrok):
        wrap.sprite.set_reverse_x(igrok, True)
        right = wrap.sprite.get_right(mach)
        polozeniex = right - wrap.sprite.get_x(igrok)
        wrap.actions.move(igrok, polozeniex + 10, polozeniey, 500)
    else:
        wrap.sprite.set_reverse_x(igrok, False)
        left = wrap.sprite.get_left(mach)
        polozeniex = left - wrap.sprite.get_x(igrok)
        wrap.actions.move(igrok, polozeniex - 10, polozeniey, 500)


def pas(kto, komy):
    xi1 = wrap.sprite.get_x(kto)
    xi2 = wrap.sprite.get_x(komy)
    if distance_to_mach(kto) >= 44:
        raise Exception('Игрок не стоит у мяча')
    if xi1 > xi2:
        razvorot_vlevo(kto)
        wrap.sprite.set_reverse_x(komy, False)
    else:
        razvorot_vpravo(kto)
        wrap.sprite.set_reverse_x(komy, True)
    x, y = vichislenie(kto, komy)
    wrap.actions.move_to(mach, x, y)


def ydar(kto, kakie_vorota):
    bydet_li_gol = random.randint(0, 1)
    if distance_to_mach(kto) >= 44:
        raise Exception('Игрок не стоит у мяча')
    if not bydet_li_gol:
        _ydar_promax(kakie_vorota)
    else:
        _ydar_gol(kakie_vorota)


def idti_s_miachom(kto, kuda_po_x, kuda_po_y):
    if distance_to_mach(kto) <= 44:
        wrap.actions.move_to(kto,kuda_po_x,kuda_po_y)
        razvorot = wrap.sprite.get_reverse_x(kto)
        if not razvorot:
            x,y = tochka_macha_sprava(kto)
            wrap.sprite.move_to(mach,x,y)
        else:
            x,y = tochka_macha_sleva(kto)
            wrap.sprite.move_to(mach,x,y)


wrap.world.create_world(900, 700, 600, 100)
vorota1 = wrap.sprite.add('battle_city_items', 450, 620, 'base_defend_steel')
vorota2 = wrap.sprite.add('battle_city_items', 450, 20, 'base_defend_brick')
wrap.sprite.set_width_percent(vorota2, 200)
wrap.sprite.set_width_percent(vorota1, 200)
wrap.sprite.move_top_to(vorota2, 0)
wrap.sprite.set_angle(vorota2, 90)
wrap.sprite.move_bottom_to(vorota1, 700)
wrap.sprite.set_angle(vorota1, -90)
mach = wrap.sprite.add('mario-enemies', 450, 350, 'duck_red_dead')
igrok1 = wrap.sprite.add('mario-1-big', 200, 200, 'walk2')
igrok2 = wrap.sprite.add('mario-1-big', 600, 200, 'walk2')
igrok3 = wrap.sprite.add('mario-2-big', 200, 500, 'walk2')
igrok4 = wrap.sprite.add('mario-2-big', 600, 500, 'walk2')
k_miachy(igrok4)
idti_s_miachom(igrok4,100,200)

