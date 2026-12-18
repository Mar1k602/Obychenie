import wrap,time

pobeda = False
get_hammer = None
hammer = None
brosok = time.time()
start = time.time()
ckor1 = 5
ckor2 = -5
x = 450
y = 750
wrap.world.create_world(500,800,1000,50)
text = wrap.sprite.add_text(f'0',250,50,text_color=[255,255,255])
prizrak1 = wrap.sprite.add('pacman', 450, 750, 'enemy_blue_down1')
turtle = wrap.sprite.add('mario-enemies', 20, 320, 'turtle_stand')
wrap.sprite.set_reverse_x(turtle,True)
while not  pobeda:
    ckor3 = 5
    time.sleep(0.001)
    time2 = time.time() - brosok
    time1 = int(time.time() - start)
    wrap.sprite_text.set_text(text,f'{time1}')
    get_top1 = wrap.sprite.get_top(prizrak1)
    get_top2 = wrap.sprite.get_top(turtle)
    get_bottom1 = wrap.sprite.get_bottom(prizrak1)
    get_bottom2 = wrap.sprite.get_bottom(turtle)
    get_centr1 = wrap.sprite.get_centery(turtle)
    if get_top1 < 0:
        ckor1 = 5
    elif get_bottom1 > 800:
        ckor1 = -5

    if get_top2 < 0:
        ckor2 = 5
    elif get_bottom2 > 800:
        ckor2 = -5
    wrap.sprite.move(prizrak1, 0, ckor1)
    wrap.sprite.move(turtle, 0, ckor2)
    if hammer != None:
        wrap.sprite.move_at_angle_point(hammer,get_centrx1,get_centry1,25)
        pobeda = wrap.sprite.is_collide_sprite(prizrak1, hammer)
        angle2 = wrap.sprite.get_angle(hammer)
        wrap.sprite.set_angle(hammer, angle2 + 10)
    if time2 > 5:
        hammer = wrap.sprite.add('mario-enemies', 50, get_centr1, 'turtle_hammer_grey')
        brosok = time.time()
        get_centrx1 = wrap.sprite.get_centerx(prizrak1)
        get_centry1 = wrap.sprite.get_centery(prizrak1)
    print(time2)
wrap.sprite.add_text(f'Вы победили', 250, 400, text_color=[255, 0, 0])
while True:
    wrap.sprite.move(prizrak1,0,4)
    angle1 = wrap.sprite.get_angle(prizrak1)
    wrap.sprite.set_angle(prizrak1,angle1 + 5)