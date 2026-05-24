from pygame import *
from pygame import time

#Hey, buddy. Let's play ping-pong.

window = display.set_mode((800, 600))
display.set_caption('Ping-Pong')
background = transform.scale(image.load("fons.jpg"), (800,600))

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

attempt = 0
lose_num = 0
win_num = 0

score1 = 0
score2 = 0
font.init()
font = font.Font(None, 50)

pings = transform.scale(image.load('ball_ping.png'),(65,65))


player1 = Rect(50, 250, 25, 150)
player2 = Rect(700, 250, 25, 150)
ball = Rect(350, 250, 50, 50)

paddle_speed = 6
ball_width = 20
ball_speed_x = 5
ball_speed_y = 5

clock = time.Clock()
fps = 60

start_ticks = time.get_ticks()  # Время запуска игры в миллисекундах
GAME_DURATION = 600  # 10 минут в секундах

game = True
game_move = True
while game:
    
    window.fill(BLACK)
    window.blit(background,(0,0))
    
    draw.rect(window, WHITE, player1)
    draw.rect(window, WHITE, player2)
    draw.rect(window, WHITE, ball, border_radius = 50)
    
    
    for e in event.get():
        if e.type == QUIT:
            game = False     
    # Управление ракетками (Клавиатура)
    keys = key.get_pressed()
    
    if keys[K_SPACE]:
        score1 = 0
        score2 = 0
        start_ticks = time.get_ticks()  # Сброс таймера
        
    # Управление первым игроком (W и S)
    if keys[K_w] and player1.top > 0:
        player1.y -= paddle_speed
    if keys[K_s] and player1.bottom < 600:
        player1.y += paddle_speed

    # Управление вторым игроком (Стрелки Вверх и Вниз)
    if keys[K_UP] and player2.top > 0:
        player2.y -= paddle_speed
    if keys[K_DOWN] and player2.bottom < 600:
        player2.y += paddle_speed

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Отскок мяча от верхней и нижней границ
    if ball.top <= 0 or ball.bottom >= 600:
        ball_speed_y *= -1

    # Отскок мяча от ракеток
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_speed_x *= -1

    if ball.left <= 0:
        score2 += 1
        ball.x, ball.y = 800 // 2 - ball_width // 2, 600 // 2 - ball_width // 2
        ball_speed_x *= -1
    if ball.right >= 800:
        score1 += 1
        ball.x, ball.y = 800 // 2 - ball_width // 2, 600 // 2 - ball_width // 2
        ball_speed_x *= -1

    score_text = font.render(f"{score1}   {score2}", True, WHITE)
    window.blit(score_text, (400,20))

    #Для игры без времени для быстрой игры:
    
    #if score1 == 10:
    #  win1 = font.render('YOU WIN!', True, (255, 215, 0))
    #  window.blit(win1,(200, 200))
    #if score2 == 10:
    #    win2 = font.render('YOU WIN!', True, (255, 215, 0))
    #    window.blit(win2,(400, 200))
    
    #if score1 == 20:
    #    win1 = font.render('YOU WIN AGAIN!', True, (255, 215, 0))
    #    window.blit(win1,(200, 200))
    #if score2 == 20:
    #    win2 = font.render('YOU WIN AGAIN!', True, (255, 215, 0))
    #    window.blit(win2,(400, 200))
    
    #if score1 == 30:
    #    win1 = font.render('STOP!!!', True, (255, 215, 0))
    #    window.blit(win1,(200, 200))
    #if score2 == 30:
    #    win2 = font.render('STOP!!!', True, (255, 215, 0))
    #    window.blit(win2,(400, 200))

    font_timer = font.render(None, 36, (0,0,0))  # Шрифт для таймера (можно использовать тот же, что и для счёта)
    
    # Вычисляем прошедшее время в секундах
    elapsed_seconds = (time.get_ticks() - start_ticks) // 1000

    if elapsed_seconds >= GAME_DURATION:
        # Останавливаем игру
        ball_speed_x = 0
        ball_speed_y = 0

        time_up_text = font.render('ВРЕМЯ ВЫШЛО!', True, RED)
        window.blit(time_up_text, (250, 250))
        
        if score1 > score2:
            win1 = font.render('YOU WIN!', True, (255, 215, 0))
            window.blit(win1,(200, 200))
        if score2 > score1:
            win2 = font.render('YOU WIN!', True, (255, 215, 0))
            window.blit(win2,(400, 200))

    else:
        # Отображаем текущее время, если лимит не исчерпан
        minutes = elapsed_seconds // 60
        seconds = elapsed_seconds % 60
        time_text = font.render(f"Time: {minutes:02}:{seconds:02}", True, WHITE)
        window.blit(time_text, (10, 10))

    # Отрисовываем таймер в левом верхнем углу
    window.blit(time_text, (10, 10))
    
    display.update()
    clock.tick(80)