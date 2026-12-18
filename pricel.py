import wrap, random


wrap.add_sprite_dir('sklad')
wrap.world.create_world(900, 700, 600, 100)
pricel = wrap.sprite.add('pacman', 200, 200, 'player2', False)
wrap.sprite.set_angle(pricel, 0)
tank1 = wrap.sprite.add('battle_city_tanks', 400, 400, 'tank_enemy_size1_green1')
coins = 0
procent = 100
text = wrap.sprite.add_text(f'Денег:{coins}', 50, 50, text_color=[255, 255, 255])
est_li_pricel = False


def denuzki(ckolko):
    global coins
    coins = coins + ckolko
    wrap.sprite_text.set_text(text, f'Денег:{coins}')


def popal():
    global coins
    costume = random.choice(
        ['tank_enemy_size1_purple1', 'tank_enemy_size1_white1', 'tank_enemy_size1_green1', 'tank_enemy_size1_yellow1'])
    wrap.sprite.set_costume(tank1, costume)
    denuzki(1)


@wrap.always(1500)
def dvizenie():
    wrap.sprite.move_to(tank1, random.randint(50, 850), random.randint(50, 650))


@wrap.on_mouse_down(wrap.BUTTON_LEFT)
def x_i_y(pos_x, pos_y):
    costume = random.choice(
        ['tank_enemy_size1_purple1', 'tank_enemy_size1_white1', 'tank_enemy_size1_green1', 'tank_enemy_size1_yellow1'])
    if wrap.sprite.is_collide_point(tank1, pos_x, pos_y):
        wrap.sprite.set_costume(tank1, costume)


@wrap.on_key_down(wrap.K_ESCAPE)
def zanovo():
    global coins, procent, est_li_pricel
    wrap.sprite.set_width_percent(pricel, 100)
    wrap.sprite.set_height_percent(pricel, 100)
    procent = 100
    est_li_pricel = False
    wrap.sprite.hide(pricel)
    denuzki(-coins)


@wrap.on_key_down(wrap.K_SPACE)
def prokachka():
    global coins, procent, est_li_pricel
    if coins >= 5:
        wrap.sprite.show(pricel)
        procent = procent + 25
        wrap.sprite.set_width_percent(pricel, procent)
        wrap.sprite.set_height_percent(pricel, procent)
        est_li_pricel = True
        denuzki(-5)


@wrap.on_mouse_move(wrap.BUTTON_LEFT)
def nazvanie(pos_x, pos_y):
    wrap.sprite.move_to(pricel, pos_x, pos_y)


@wrap.on_mouse_down(wrap.BUTTON_LEFT)
def pricel1(pos_x, pos_y):
    if (est_li_pricel and wrap.sprite.is_collide_sprite(pricel, tank1)) or wrap.sprite.is_collide_point(tank1, pos_x,
                                                                                                        pos_y):
        popal()
