import wrap

wrap.world.create_world(900, 700, 600, 100)
sprite1 = wrap.sprite.add('pacman', 200, 200, 'player2')
prividenie = wrap.sprite.add('pacman',450,350,'enemy_blue_down1',False)


@wrap.on_key_always(wrap.K_UP)
def go():
    wrap.sprite.move_at_angle_dir(sprite1,3)


@wrap.on_key_always(wrap.K_RIGHT, wrap.K_LEFT, delay=70)
def set_angle_right(keys):
    ygol = wrap.sprite.get_angle(sprite1)
    na_skolko = 5 if wrap.K_RIGHT in keys else -5
    wrap.sprite.set_angle(sprite1, ygol + na_skolko)


@wrap.on_mouse_move()
def go_to_mouse(pos_x,pos_y):
    wrap.sprite.move_to(prividenie,pos_x,pos_y)

@wrap.on_mouse_down(wrap.BUTTON_LEFT)
def poiavlenie():
    wrap.sprite.show(prividenie)


@wrap.on_mouse_up(wrap.BUTTON_LEFT)
def poiavlenie():
    wrap.sprite.hide(prividenie)


@wrap.always(10)
def go_to_prividenie():
    if wrap.sprite.is_visible(prividenie):
        x = wrap.sprite.get_x(prividenie)
        y = wrap.sprite.get_y(prividenie)
        wrap.sprite.move_at_angle_point(sprite1,x,y,3)
        wrap.sprite.set_angle_to_point(sprite1,x,y)

