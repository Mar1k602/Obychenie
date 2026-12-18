import random,wrap,math

pobeda = False
vod_x = 50
vod_y = 80
x =random.randint(50,650)
y = random.randint(70,550)

wrap.world.create_world(700,600,810,200)
mario = wrap.sprite.add('mario-1-big',50,80,'stand')
cvetok = wrap.sprite.add('mario-items',x,y,'flower2',False)
while not pobeda:
    wrap.actions.set_angle_to_point(mario, x, y)
    tochka = wrap.sprite.add('pacman', vod_x, vod_y, 'dot')
    rasst = math.dist([vod_x, vod_y], [x, y])
    wrap.sprite.add_text(f'до клада {rasst:.0f}',vod_x , vod_y-40, text_color=(100, 100, 100), bold=True)
    vod_x = int(input('Куда идти по X? - '))
    vod_y = int(input('Куда идти по Y? - '))
    wrap.actions.move_to(mario, vod_x, vod_y)
    pobeda = wrap.sprite.is_collide_sprite(mario,cvetok)
wrap.sprite.show(cvetok)
wrap.sprite.add_text(f'Вы победили', 350, 300, text_color=(134, 7, 0), bold=True)