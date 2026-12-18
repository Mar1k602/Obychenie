import time, wrap


def poavlenie(tank):
    zvezda = wrap.sprite.add('battle_city_items', wrap.sprite.get_x(tank), wrap.sprite.get_y(tank),'effect_appearance1')
    time.sleep(0.5)
    wrap.sprite.set_costume(zvezda, 'effect_appearance4')
    time.sleep(0.5)
    wrap.sprite.set_costume(zvezda, 'effect_appearance1')
    time.sleep(0.5)
    wrap.sprite.set_costume(zvezda, 'effect_appearance4')
    time.sleep(0.5)
    wrap.sprite.set_costume(zvezda, 'effect_appearance1')
    time.sleep(0.5)
    wrap.sprite.set_costume(zvezda, 'effect_appearance4')
    wrap.sprite.remove(zvezda)
    wrap.sprite.show(tank)


def go_right(tank, distance):
    wrap.actions.set_angle(tank, 90)
    get_right1 = wrap.sprite.get_right(tank)
    if distance > 900 - get_right1:
        max3 = 900 - get_right1
        wrap.actions.move(tank, max3, 0)
    else:
        wrap.actions.move(tank, distance, 0)


def go_left(tank, distance):
    wrap.actions.set_angle(tank, 270)
    get_left = wrap.sprite.get_left(tank)
    if get_left - distance < 0:
        max1 = -get_left
        wrap.actions.move(tank, max1, 0)
    else:
        wrap.actions.move(tank, -distance, 0)


def go_down(tank, distance):
    wrap.actions.set_angle(tank, 180)
    get_bottom1 = wrap.sprite.get_bottom(tank)
    if distance > 700 - get_bottom1:
        max2 = 700 - get_bottom1
        wrap.actions.move(tank, 0, max2)
    else:
        wrap.actions.move(tank, 0, distance)


def go_up(tank, distance):
    wrap.actions.set_angle(tank, 0)
    get_top1 = wrap.sprite.get_top(tank)
    if get_top1 - distance < 0:
        max1 = -get_top1
        wrap.actions.move(tank, 0, max1)
    else:
        wrap.actions.move(tank, 0, -distance)


def shoot(tank, distance):
    if tank == tank1:
        protivnik = tank2
    else:
        protivnik = tank1
    if wrap.sprite.get_angle(tank) == 0:
        top = wrap.sprite.get_top(tank)
        x = wrap.sprite.get_x(tank)
        bullet = wrap.sprite.add('battle_city_items',x,top,'bullet')
        wrap.sprite.set_angle(bullet, 0)
        wrap.actions.move(bullet, 0, -distance)
    elif wrap.sprite.get_angle(tank) == 180:
        bottom = wrap.sprite.get_bottom(tank)
        x = wrap.sprite.get_x(tank)
        bullet =wrap.sprite.add('battle_city_items',x,bottom,'bullet')
        wrap.sprite.set_angle(bullet,180 )
        wrap.actions.move(bullet,0 , distance)
    elif wrap.sprite.get_angle(tank) == 90:
        right = wrap.sprite.get_right(tank)
        y = wrap.sprite.get_y(tank)
        bullet =wrap.sprite.add('battle_city_items',right,y,'bullet')
        wrap.sprite.set_angle(bullet,90)
        wrap.actions.move(bullet, distance, 0)
    elif wrap.sprite.get_angle(tank) == -90:
        left = wrap.sprite.get_left(tank)
        y = wrap.sprite.get_y(tank)
        bullet =wrap.sprite.add('battle_city_items',left,y,'bullet')
        wrap.sprite.set_angle(bullet,-90)
        wrap.actions.move(bullet, -distance, 0)
    if wrap.sprite.is_collide_sprite(bullet,protivnik) == True:
        wrap.sprite.hide(protivnik)
        wrap.sprite.add('battle_city_items',wrap.sprite.get_x(protivnik),wrap.sprite.get_y(protivnik),'effect_explosion3')


wrap.world.create_world(900, 700)
tank1 = wrap.sprite.add('battle_city_tanks', 250, 100, 'tank_enemy_size1_green1', False)
poavlenie(tank1)
tank2 = wrap.sprite.add('battle_city_tanks', 600, 400, 'tank_enemy_size1_yellow1', False)
poavlenie(tank2)
go_right(tank1,350)
go_down(tank1,1)
shoot(tank1,300)
