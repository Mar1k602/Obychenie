import wrap, random

wrap.world.create_world(1200, 700)
prizrak = wrap.sprite.add('pacman', random.randint(1, 1200), random.randint(1, 700), 'enemy_blue_down1')
kord1 = wrap.sprite.get_x(prizrak)
kord2 = wrap.sprite.get_y(prizrak)
x = random.randint(1, 1200)
y = random.randint(1, 700)
wrap.sprite.add('pacman', x, y, 'dot')
if kord1 > x:
    wrap.sprite.set_costume(prizrak, 'enemy_blue_left1',)
else:
    wrap.sprite.set_costume(prizrak, 'enemy_blue_right1')
wrap.actions.move_to(prizrak, x, kord2, )
if kord2 > y:
    wrap.sprite.set_costume(prizrak, 'enemy_blue_up1')
else:
    wrap.sprite.set_costume(prizrak, 'enemy_blue_down1')
wrap.actions.move_to(prizrak, x, y, )
