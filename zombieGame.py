import turtle
import time
import random
import sys

turtle.hideturtle()
screen = turtle.Screen()
screen.setup(500, 500)
screen.tracer(0)
turtle.color("black")
player = turtle.Turtle()
player.speed(0)
player.penup()
player.shape('classic')
player.turtlesize(stretch_wid=4, stretch_len=4, outline=2)
hearts = []

boss = turtle.Turtle()
boss_charge_timer = 0
boss_hp = 0
boss.shape('square')
boss.turtlesize(stretch_wid=4, stretch_len=4, outline=2)
boss.hideturtle()
boss.color("black", "green")
boss.penup()
# boss.goto(-1000, -1000)

def initHealth():
  for i in range(5):
    heart = turtle.Turtle()
    heart.penup()
    heart.goto(-550 + i*100,280)
    heart.speed(0)
    screen.register_shape("health.gif")
    heart.shape("health.gif")
    heart.turtlesize(stretch_wid=4, stretch_len=4, outline=2)
    hearts.append(heart)

def up():
  player.forward(50)
def track(event):
  width = screen.window_width()
  height = screen.window_height()
  canvas_x = event.x - (width / 2)
  canvas_y = (height / 2) - event.y

  player.setheading(player.towards(canvas_x, canvas_y))
  
t = time.time()
bullets = []

def shoot(x, y):
  global t
  if time.time() - t > 0.7:
    t = time.time()
    bullet = turtle.Turtle()
    bullet.hideturtle()
    bullet.penup()
    bullet.goto(player.pos())
    bullet.showturtle()
    bullet.turtlesize(stretch_wid=2, stretch_len=2, outline=2)
    bullet.setheading(player.heading())
    bullets.append(bullet)
  
def removeHeart():
  if len(hearts) != 0:
    removedHeart = hearts.pop(len(hearts) - 1)
    removedHeart.goto(random.randint(-1000, -1000), random.randint(-1000, -1000))
  

screen.getcanvas().bind('<Motion>', track)

screen.listen()
screen.onkey(up, "space")
screen.onscreenclick(shoot)
health = 5
killed = 0
initHealth()
def game_loop():
  global killed, health, boss_hp, boss_charge_timer
  for bullet in bullets:
    bullet.forward(10)
    if bullet.distance(boss) < 30:
      boss_hp -= 1
      print(boss_hp)     
      if boss_hp <= 0:
        boss.goto(-1000, -1000)
      bullet.goto(-1000, -1000)
      bullets.remove(bullet)
      del bullet
    else:
      for enemy in enemies:
        if bullet.distance(enemy) < 20:
            enemy.goto(random.randint(-1000, -1000), random.randint(-1000, -1000))
            enemies.remove(enemy)
            del enemy
            killed += 1
            if killed == 100:
              spawnBoss()
              clearEnemies()
              enemies.clear()
            else:
              spawn(random.randint(1, 2))
            bullet.goto(-1000, -1000)
            bullets.remove(bullet)
            del bullet
            break
  
  for enemy in enemies:
    enemy.forward(1)
    enemy.setheading(enemy.towards(player))
    if enemy.distance(player) < 10:
      enemy.goto(random.randint(-1000, -1000), random.randint(-1000, -1000))
      enemies.remove(enemy)
      del enemy
      health -= 1
      removeHeart()
      spawn(random.randint(1, 2))
  if health <= 0:
    lose()

  if boss_hp > 0:
    if boss_charge_timer > 0:
      boss.forward(10)
      boss.pencolor("red")
    else:
      boss.forward(1)
      boss.setheading(boss.towards(player))
    boss_charge_timer -= 1
    if boss_charge_timer < -100:
      boss_charge_timer = 50
    if boss.distance(player) < 20:
      health -= 5
      boss.backward(200)
      boss_charge_timer = -1
      time.sleep(1)
      removeHeart()
      removeHeart()
      removeHeart()
      removeHeart()
      removeHeart()
  if killed == 100 and boss_hp == 0:
    turtle.clearscreen()
    turtle.color("red")
    turtle.write("YOU WIN!", align="center", font=("Courier", 125, "bold"))
    time.sleep(1)
    sys.exit()
    
  
  turtle.penup()
  turtle.goto(120, 250)
  turtle.clear()
  if killed != 100:
    turtle.write("Killed: "+ str(killed), align="center", font=("Courier", 50, "bold"))
  turtle.goto(-200, -250)
  if boss_hp > 0:
    turtle.write("Hp: " + str(boss_hp), align="center", font=("Courier", 20, "bold"))
  screen.update() 
  screen.ontimer(game_loop, 16)


def clearEnemies():
  for oneEnemy in enemies:
      oneEnemy.clear()
      oneEnemy.hideturtle()
enemies = []
def enemy():
  if killed < 100:
    enemy = turtle.Turtle()
    enemy.penup()
    enemy.goto(random.randint(-500, 500), random.randint(-300, 300))
    enemy.speed(0)
    enemy.shape('square')
    enemy.turtlesize(stretch_wid=2, stretch_len=2, outline=2)
    enemies.append(enemy)


def spawnBoss():
  global boss_hp
  boss.goto(230, 0)
  boss.showturtle()
  boss_hp = 10
  boss.color("green")
  for oneEnemy in enemies:
    oneEnemy.goto(random.randint(-1000, -1000), random.randint(-1000, -1000))
    enemies.remove(oneEnemy)
    del oneEnemy

def spawn(num):
  for i in range(num):
    enemy()
    
def lose():
  turtle.clearscreen()
  turtle.color("red")
  turtle.write("GAME OVER!", align="center", font=("Courier", 125, "bold"))
  time.sleep(1)
  sys.exit()
  
game_loop()
spawn(1)
screen.mainloop()
