#Type python game.py to run

from cmu_graphics import *
import random
import math

app.Difficulty = 0
EndlessMode = Label('', 200, 270, bold=True)
Difficulty = Label('', 200, 285, bold=True)
Energy = Circle(200, 215, 85, border=gradient('black', 'grey', 'lightgrey', 'black'), fill=gradient('white', 'white', 'white', 'lightCyan', 'lightskyblue', 'mediumBlue', start='center'))
Energy.visible = False
app.Energy = 0

#Everything for the 1st Boss
app.BossHealth = 2500
app.BossShootCD = 0
app.BossStopCD = 0
app.BossSpawned = 0
app.BossAttack = 450
app.BossAttackCD = 0
app.BossRandomAttack = 0
Tracer = Circle(35, 75, 5)
BossHP = Label("Boss Health: " + str(app.BossHealth), 200, 120)
Boss = Rect(10, 50, 50, 50, fill=gradient('crimson', 'orange', 'crimson', 'darkred', 'black', start='center'), border=gradient('black', 'grey', 'lightgrey', 'grey', 'black'))
#fill=gradient('crimson', 'orange', 'crimson', 'darkred', 'black', start='center'), border=gradient('black', 'grey', 'lightgrey', 'grey', 'black'))
BossHP.visible=False
Boss.visible=False
Tracer.visible=False

bossShoot = Group()
BossProjectile = Group()
BossPoison = Group()

MovementGroup = Group()

#Everything for the 2nd Boss
Tracer3 = Circle (200, 200, 10)
Tracer2 = Circle(300, 100, 10)
TestCircle = Circle(-100, -100, 30)
Boss2 = RegularPolygon(100, 100, 30, 6, fill=gradient('deepPink', 'darkMagenta', 'blueViolet', start='center'), border='black')
app.MoveTo = 0
app.MoveAgain = 0

BossHpBorder = Rect(100, 10, 55, 10)
BossHp = Rect(103, 12.5, 50, 5, fill='red')
app.BossHP2 = 0

app.BossAttack2 = 0
app.BossIsAttacking = 0
app.IsAttacking = 0
app.BossAttackCD2 = 0
app.BossStopCD2 = 0

Tracer3.visible = False
Tracer2.visible = False
Boss2.visible = False
BossHpBorder.visible = False
BossHp.visible = False

drawLine = Line(0, 0, 1, 1, lineWidth=20, visible=False)



#Variables
#Current Health
app.currentHealth = 100
#Gold
app.gold = 0
#Current Wave & Enemys
app.enemys = 5
app.enemysleft = 5
app.enemysinwave = 5
app.wave = 1
#Knife Timer
app.knifetimer = 0
#DirectionCheck
app.direction = 0
app.currentdirection = 0

#StepsPerSecond
app.stepsPerSecond = 35

#Game Paused
app.paused1 = 0

#Shop Item
app.PotBuff = 0
app.turretsLeft = 0
app.InShop = 0

#Attack
Attack1 = Arc(1000, 250, 20, 60, 0, 90, rotateAngle=50, fill=None)
Attack2 = Rect(1000, 250, 4, 9, rotateAngle=50, fill=None)

#Spawn Points
Base1 = Star(5, 45, 65, 10, fill=gradient('white', 'gray'), rotateAngle=0)
Base2 = Star(395, 395, 65, 10, fill=gradient('white', 'gray'), rotateAngle=0)


#Enemy Group & Enemys
EG = Group()
app.random = 0
app.time = 0
app.randomtime = 100


#Border
wall = Rect(0, 40, 400, 360, fill=None, border='gray', borderWidth=2)
wall2 = Rect(0, 0, 400, 40, fill='lightgray')

#Top Display
HP = Label("Base HP", 275, 12.5)
HealthBorder = Rect(245, 20, 110, 20, fill='black')
HealthBar = Rect(250, 25, app.currentHealth, 10, fill='red')
EnemysLabel = Label("Enemys Left: " + str(app.enemys), 60, 30, fill='black')
WaveLabel = Label("Wave: " + str(app.wave), 42, 15, fill='black')
BankLabel = Label("CLICK TO BUY", 200, 155, fill='orange', bold=True)
GoldLabel = Label("Bank: " + str(app.gold) + "g", 200, 170, fill='black')

#Random Shopkeeper
app.SpawnShopkeeper = 0
app.ShopkeeperSpawned = 0
app.ShopkeeperDuration = 0
Shopkeeper = Rect(190, 70, 20, 20, fill=None)                   #fill='red', border='maroon'
ShopkeeperLabel = Label("CLICK TO BUY", 200, 50, fill=None)     #fill='orange'
ShopkeeperSelling = Label("", 200, 63, fill='black') 

#The Player
app.playerHealth = 50
app.damageTick = 0
app.died = 0
app.respawnTime = 0
PlayerHealthBorder = Rect(100, 10, 55, 10, fill='black')
PlayerHealthBar = Rect(103, 12.5, app.playerHealth, 5, fill='red')
player = Rect(190, 250, 20, 20, fill='lime', border='green')
playerMovement = 4 
app.Damage = 25    #Default 25
app.cooldown = 0
app.ShopkeeperBuffGold = 0
app.ShopkeeperBuffRegen = 0
app.SBRCD = 0

Player = Group()
Player.add(player)
HouseShoot = Group()
Projectile = Group()
TurretsG = Group()
TurretsG1 = Group()
TurretLabel = Group()
#player dies should become invisible for 2 seconds allowing enemys to attack house

#The House
HouseCheck = Rect(175, 179, 50, 61, fill='white')
House = Rect(200, 220, 40, 40, align='center', fill=gradient('saddleBrown','darkgoldenrod','saddleBrown', start='left'), border='black')
Polygon(175, 200, 200, 179, 225, 200, fill=gradient('darkSlateGray', 'lightSlateGray', 'darkSlateGray', start='left'), border='black')
Rect(190, 215, 8, 8, align='center', fill='skyBlue', border='black')
Rect(210, 215, 8, 8, align='center', fill='skyBlue', border='black')
Rect(200, 233.5, 8, 12, align='center', fill='peru', border='black')
HouseTurret = Circle(200, 200, 5, fill='black')
app.turretUpgrade = 0
app.HCD = 0
app.TurretCooldown = 50

#Shop Background
ShopBG = Rect(50, 80, 300, 280, fill=gradient('white', 'lightGrey'), borderWidth=5, border=gradient('black', 'grey', 'lightgrey', 'grey', 'black'))

#Bank Name
ShopName = Label ("BANK", 200, 110, fill=gradient('darkgoldenrod', 'goldenrod', 'darkgoldenrod'), size=25, bold=True, border='black', borderWidth=0.4)

#Exit Button
ShopExit = Rect(60, 90, 50, 15, fill=gradient('crimson', 'firebrick'), border=gradient('dimGrey', 'black'))
ShopExitL = Label("EXIT", 85, 97, fill='white')


#Base HP Cost
CShopBase = Rect(80, 140, 70, 20, fill=gradient('crimson', 'firebrick'), border=gradient('dimGrey', 'black'))
CShopBaseL = Label("Cost: 5g", 115, 150, fill='white')

#Base HP Display
DShopBase = Rect(200, 130, 120, 40, fill=gradient('dimGrey', 'black'))
DShopBaseL = Label("Add +1 Base HP", 260, 150, fill='white') 



#Damage Upgrade Cost
CShopDamage = Rect(80, 200, 70, 20, fill=gradient('crimson', 'firebrick'), border=gradient('dimGrey', 'black'))
CShopDamageL = Label("Cost: 10g", 115, 210, fill='white')

#Damage Display
DShopDamage = Rect(200, 190, 120, 40, fill=gradient('dimGrey', 'black'))
DShopDamageL = Label("Add +2 Damage", 260, 200, fill='white')
DShopDamageL2 = Label("to your sword", 260, 220, fill='white')



#Turret Cost
CShopTurret = Rect(80, 260, 70, 20, fill=gradient('crimson', 'firebrick'), border=gradient('dimGrey', 'black'))
CShopTurretL = Label("Cost: 15g", 115, 270, fill='white')

#Turret Display
DShopTurret = Rect(200, 250, 120, 40, fill=gradient('dimGrey', 'black'))
DShopTurretL = Label("Placeable turret that", 260, 260, fill='white')
DShopTurretL2 = Label("lasts for 30s", 260, 280, fill='white')



#Potion Cost
CShopPot = Rect(80, 320, 70, 20, fill=gradient('crimson', 'firebrick'), border=gradient('dimGrey', 'black'))
CShopPotL = Label("Cost: 20g", 115, 330, fill='white')

#Potion Display
DShopPot = Rect(200, 310, 120, 40, fill=gradient('dimGrey', 'black'))
DShopPotL = Label("Do +10 damage ", 260, 320, fill='white')
DShopPotL2 = Label(" for 30s", 260, 340, fill='white')

#Start Screen Menu
app.start = 0
app.paused1 = 1
StartScreen1 = Rect(10, 50, 380, 340, fill='lightgrey', border='red', borderWidth=5)
StartScreen2 = Label("Use W, A, S, D to Move", 100, 90)
StartScreen3 = Label("Use Space/Left Click to Attack", 118, 110)
StartScreen4 = Label("The Game ends when your Base reaches 0 HP", 163.5, 150)
StartScreen5 = Label("You respawn 2 Seconds after Dying", 132, 170)
StartScreen6 = Label("You can earn Gold by killing Enemies", 138, 210)
StartScreen7 = Label("Spend Gold in the Bank or at Shopkeepers", 155, 230)
StartScreen8 = Label("Purchase Upgrades and Defend your Base", 155, 250)
StartScreen9 = Label("Good Luck", 70, 270, bold=True)
StartScreen10 = Rect(40, 290, 100, 15, fill='white', border='black')
StartScreen11 = Label("Click to Play", 90, 297.5, fill='green')


#[!] This is the Settings Area where you can adjust settings [!]
#Set Turret Despawn to False    #Default = 1
app.canDespawn = 1

#Set Time between Waves     #Default = 500
app.waveTime = 500

#Duration the Shopkeeper stays for      #Default = 1000
app.ShopkeeperLifetime = 1000


Clicker = Circle(0, 0, 10, fill=None)


def GameOver():
    app.Energy = 0
    app.Difficulty = 0
    EndlessMode.value=''
    Difficulty.value=''
    BossHP.visible=False
    Boss.visible=False
    Tracer.visible=False
    Energy.visible = False
    app.BossHealth = 2500
    app.BossShootCD = 0
    app.BossStopCD = 0
    app.BossSpawned = 0
    app.BossAttack = 450
    app.BossAttackCD = 0
    app.BossRandomAttack = 0
    app.BossAttack2 = 0
    app.BossIsAttacking = 0
    app.IsAttacking = 0
    app.BossAttackCD2 = 0
    app.BossStopCD2 = 0
    Tracer3.visible = False
    Tracer2.visible = False
    Boss2.visible = False
    BossHpBorder.visible = False
    BossHp.visible = False
    app.MoveTo = 0
    app.MoveAgain = 0
    app.BossHP2 = 0
    app.currentHealth = 100
    app.gold = 0
    app.enemys = 5
    app.enemysleft = 5
    app.enemysinwave = 5
    app.wave = 1
    app.knifetimer = 0
    app.direction = 0
    app.currentdirection = 0
    app.stepsPerSecond = 35
    app.paused1 = 1
    app.PotBuff = 0
    app.turretsLeft = 0
    app.InShop = 0
    app.random = 0
    app.time = 0
    app.randomtime = 100
    app.playerHealth = 50
    app.damageTick = 0
    app.died = 0
    app.respawnTime = 0
    playerMovement = 4 
    app.Damage = 25
    app.cooldown = 0
    app.ShopkeeperBuffGold = 0
    app.ShopkeeperBuffRegen = 0
    app.SBRCD = 0
    HouseTurret.fill='black'
    app.turretUpgrade = 0
    app.HCD = 0
    app.TurretCooldown = 50
    app.start = 0
    app.waveTime = 500
    app.ShopkeeperLifetime = 1000
    app.SpawnShopkeeper = 0
    app.ShopkeeperSpawned = 0
    app.ShopkeeperDuration = 0
    Shopkeeper.fill=None              
    ShopkeeperLabel.fill=None    
    ShopkeeperSelling.value = ''
    HealthBar.width = 100
    HealthBar.fill='red'
    
    Shopkeeper.border=None
    player.centerX = 200
    player.centerY = 260
    PlayerHealthBar.width = 50
    EnemysLabel.value = "Enemys Left: " + str(app.enemys)
    WaveLabel.value = "Wave: " + str(app.wave)
    GoldLabel.value = "Bank: " + str(app.gold)
    PlayerHealthBar.fill = 'red'
    player.fill='lime'
    player.border='black'
    
    StartScreen1.visible=True
    StartScreen2.visible=True
    StartScreen3.visible=True
    StartScreen4.visible=True
    StartScreen5.visible=True
    StartScreen6.visible=True
    StartScreen7.visible=True
    StartScreen8.visible=True
    StartScreen9.visible=True
    StartScreen10.visible=True
    StartScreen11.visible=True
    
    for Enemy in EG:
        EG.remove(Enemy)
    for Missle in Projectile:
        Projectile.remove(Missle)
    for PlayerMissle in HouseShoot:
        HouseShoot.remove(PlayerMissle)
    for TurretLabel1 in TurretLabel:
        TurretLabel.remove(TurretLabel1)
    for Turret in TurretsG:
        TurretsG.remove(Turret)
    for Poison in BossPoison:
        BossPoison.remove(Poison)
    for Turret1 in TurretsG1:
        TurretsG1.remove(Turret1)
    for BM in BossProjectile:
        BossProjectile.remove(BM)

def onStep(): #Loop
    if (app.BossSpawned == 1):
        BossAlive()
    
    
    app.playerHealth2 = 50 - app.playerHealth
    PlayerHealthBorder.centerX = player.centerX
    PlayerHealthBorder.centerY = player.centerY - 17.5
    PlayerHealthBar.centerX = player.centerX - (app.playerHealth2 / 2)
    PlayerHealthBar.centerY = player.centerY - 17.5
    
    
    if (app.BossHP2 > 0):
        app.BossStopCD2 -= 1
        Boss2.rotateAngle += 10
        BossMove2()
        BossMove2()
        BossMove2()
        Boss2Attack()
    
        app.BossHealth2 = 3250 - app.BossHP2
        BossHpBorder.centerX = Boss2.centerX
        BossHpBorder.centerY = Boss2.centerY - 38
        BossHp.centerX = Boss2.centerX - app.BossHealth2 / 150
        BossHp.centerY = Boss2.centerY - 38
        
    if (app.PotBuff > 0):
        app.PotBuff -= 1
    
    if (app.paused1 >= 1):
        app.stepsPerSecond = 0.000001
    if (app.paused1 <= 0):
        app.stepsPerSecond = 35
    
    if (app.damageTick >= 5):
        player.fill='lime'
    
    if (app.ShopkeeperBuffRegen == 1 and app.SBRCD <= 0):
        playerhealthBar(-2)
        app.SBRCD = 50
    
    if (app.turretUpgrade > 0 and app.HCD <= 0):
        app.HCD = app.TurretCooldown
        PlayerMissle = Circle(200, 200, 5, fill='red', border='black', borderWidth=2)
        turretShoot(PlayerMissle)
        PlayerMissle.DeltaX = PlayerMissle.BestX - PlayerMissle.centerX
        PlayerMissle.DeltaY = PlayerMissle.BestY - PlayerMissle.centerY
        PlayerMissle.TargetDir = math.atan2(PlayerMissle.DeltaY, PlayerMissle.DeltaX)
        PlayerMissle.XVel = math.cos(PlayerMissle.TargetDir) * 5
        PlayerMissle.YVel = math.sin(PlayerMissle.TargetDir) * 5
        HouseShoot.add(PlayerMissle)
    
    if (app.respawnTime <= 0 and app.died == 1):
        player.centerX = 200
        player.centerY = 260
        app.died = 0
        app.playerHealth = 50
        PlayerHealthBar.fill='red'
        PlayerHealthBar.width = 50
        SpawnShopkeeper()
    
    app.ShopkeeperLifetime -= 1
    if (app.ShopkeeperLifetime <= 0):
        Shopkeeper.fill = None
        Shopkeeper.border = None
        ShopkeeperLabel.fill = None
        ShopkeeperSelling.fill = None
        ShopkeeperLabel.value = ''
        ShopkeeperSelling.value = ''
    
    GamePaused()
    healthBar(0)
    app.BossAttackCD += 1
    app.BossAttackCD2 += 1
    app.SBRCD -= 1
    app.damageTick += 1
    app.knifetimer -= 1
    app.respawnTime -= 1
    Base1.rotateAngle += 2.5
    Base2.rotateAngle -= 2.5
    app.HCD -= 1
    GoldLabel.value = "Bank: " + str(app.gold) + "g"
    app.cooldown += 1
    
    if (app.BossAttackCD == 5):
        Boss.fill=gradient('crimson', 'orange', 'crimson', 'darkred', 'black', start='center')
        
    if (Boss.hitsShape(Attack1) and app.BossAttackCD > 10 and Boss.visible == True):
                if (app.PotBuff > 0):
                    app.BossHealth -= app.Damage
                if (app.PotBuff <= 0):
                    app.BossHealth -= app.Damage + 10
                    
                if (app.BossHealth <= 0):
                    app.BossSpawned = 0
                    BossHP.visible=False
                    Boss.visible=False
                    Tracer.visible=False
                    app.gold += 50
                    app.enemys = 10
                    app.enemysleft = 10
                    app.enemysinwave = app.enemys
                    app.wave += 1
                    WaveLabel.value = "Wave: " + str(app.wave)
                    EnemysLabel.value = "Enemys Left: " + str(app.enemys)
                    for BM in BossProjectile:
                        BossProjectile.remove(BM)
                    
                
                Boss.fill=gradient('black', 'darkred', 'crimson', 'orange', 'crimson', start='center')
                app.BossAttackCD = 0
                BossHP.value = ("Boss Health: " + str(app.BossHealth))
                
                
    if (Boss2.hitsShape(Attack1) and app.BossAttackCD2 > 10 and Boss2.visible == True):
                if (app.PotBuff > 0):
                    app.BossHealth -= app.Damage
                if (app.PotBuff <= 0):
                    app.BossHP2 -= app.Damage + 10
                    
                if (app.BossHP2 <= 0):
                    Tracer3.visible = False
                    Tracer2.visible = False
                    Boss2.visible = False
                    BossHpBorder.visible = False
                    BossHp.visible = False
                    EndlessMode.value='You Won! Endless Mode is now Active'
                    Difficulty.value='Difficulty: ' + str(app.Difficulty)
                    
                
                app.BossAttackCD2 = 0
                if (app.BossHP2 <= 0):
                    BossHp.visible = False
                    
                if (app.BossHP2 > 0):
                    BossHp.width = app.BossHP2 / 65
                    
    if (app.enemys <= 0 and app.enemysleft <= 0 and app.BossSpawned == 0 and app.BossHP2 <= 0):
        app.wave += 1
        if (app.wave == 10):
            WaveLabel.value = "Wave: " + str(app.wave)
            app.enemys = 0
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
            app.BossSpawned = 1
            app.BossHP = 1000
            BossHP.visible=True
            Boss.visible=True
            Tracer.visible=True
            
        else:
            if (app.wave == 20):
                app.BossHP2 = 3250
                
                WaveLabel.value = "Wave: " + str(app.wave)
                app.enemys = 0
                EnemysLabel.value = "Enemys Left: " + str(app.enemys)
            
                Tracer3.visible = True
                Tracer2.visible = True
                Boss2.visible = True
                BossHpBorder.visible = True
                BossHp.visible = True
            
            else:    
                app.enemys = app.enemysinwave + 5
                app.enemysleft = app.enemys
                app.enemysinwave = app.enemys
                WaveLabel.value = "Wave: " + str(app.wave)
                EnemysLabel.value = "Enemys Left: " + str(app.enemys)
                app.randomtime = app.waveTime
                if (app.wave > 20 and app.Difficulty <= 10):
                    app.Difficulty += 1
                    Difficulty.value='Difficulty: ' + str(app.Difficulty)
                SpawnShopkeeper()
            
                app.random = random.randint(1,2)
            
                if (app.random == 1):
                    EnemyX = Star(30, 50, 15, 8, fill=gradient('yellow', 'gold', 'black', 'black'))
                    EnemyX.EnemyType = 3
                    EnemyX.EnemyHealth = 100 + (25 * app.wave)
                    EnemyX.AttackCD = 0
        
                    EG.add(EnemyX)
    
    for Missle in Projectile:
        Missle.centerX += Missle.XVel
        Missle.centerY += Missle.YVel
        if (Missle.centerX < 0 or Missle.centerX > 400):
            Projectile.remove(Missle)
        if (Missle.centerY < 40 or Missle.centerY > 400):
            Projectile.remove(Missle)
        if (Missle.hitsShape(HouseCheck)):
            Projectile.remove(Missle)
            
    for PlayerMissle in HouseShoot:
        PlayerMissle.centerX += PlayerMissle.XVel
        PlayerMissle.centerY += PlayerMissle.YVel
        if (PlayerMissle.centerX < 0 or PlayerMissle.centerX > 400):
            HouseShoot.remove(PlayerMissle)
        if (PlayerMissle.centerY < 40 or PlayerMissle.centerY > 400):
            HouseShoot.remove(PlayerMissle)
    
    for TurretLabel1 in TurretLabel:
        TurretLabel1.Lifespan -= app.canDespawn
        #TurretLabel1.value = "Time: " + str(TurretLabel1.Lifespan)
        TurretLabel1.value = "" + str(TurretLabel1.Lifespan)
        if (TurretLabel1.Lifespan <= 0):
            TurretLabel.remove(TurretLabel1)
    
    app.time += 1
    if (app.time >= app.randomtime and app.enemys > 0):
        app.time = 0
        if (app.Difficulty <= 0):
            app.randomtime = random.randint(25, 100)
            
        if (app.Difficulty >= 1):
            app.randomtime = random.randint(25, 75)
            app.randomtime -= app.Difficulty * 2
        spawnEnemy()
        
    for Turret in TurretsG:
        Turret.Lifespan -= app.canDespawn
        Turret.ShootCD += 1
        
        if (Turret.ShootCD >= 100):
            Turret.ShootCD = 0
            Missle = Circle(Turret.centerX, Turret.centerY, 5, fill='black')
            turretShoot(Missle)
            Missle.DeltaX = Missle.BestX - Missle.centerX
            Missle.DeltaY = Missle.BestY - Missle.centerY
            Missle.TargetDir = math.atan2(Missle.DeltaY, Missle.DeltaX)
            Missle.XVel = math.cos(Missle.TargetDir) * 5
            Missle.YVel = math.sin(Missle.TargetDir) * 5
            Projectile.add(Missle)
            
        
        if (Turret.Lifespan <= 0):
            TurretsG.remove(Turret)
        
    
    for Poison in BossPoison:
        Poison.lifetime -= 1
        if (Poison.lifetime <= 0):
            BossPoison.remove(Poison)
            
        if (Poison.hitsShape(player) and app.damageTick >= 5):
                playerhealthBar(5)
                app.damageTick = 0
                player.fill = 'red'
        
    for Turret1 in TurretsG1:
        Turret1.Lifespawn -= app.canDespawn
        
        if (Turret1.Lifespawn <= 0):
            TurretsG1.remove(Turret1)


    for BM in BossProjectile:
        BM.centerX += BM.XVel
        BM.centerY += BM.YVel
        
        if (BM.hitsShape(player) and app.damageTick >= 5):
                playerhealthBar(2)
                app.damageTick = 0
                player.fill = 'red'
        
        if (BM.centerX < 0 or BM.centerX > 400):
            BossProjectile.remove(BM)
            
        if (BM.centerY < 40 or BM.centerY > 400):
            BossProjectile.remove(BM)
            
            
    for Enemy in EG:
        if (Enemy.visible == True):
            Enemy.AttackCD += 1
            EX = Enemy.centerX - player.centerX
            EY = Enemy.centerY - player.centerY
            Enemy.rotateAngle += 10
            if (EX > 0):
                Enemy.centerX -= 1
            if (EX < 0):
                Enemy.centerX += 1
            if (EY > 0):
                Enemy.centerY -= 1
            if (EY < 0):
                Enemy.centerY += 1
                
            for Missle in Projectile:
                if (Missle.hitsShape(Enemy) and Enemy.AttackCD > 10):
                    Enemy.EnemyHealth -= 25
                    Enemy.AttackCD = 0
                    Enemy.fill='red'
                    Projectile.remove(Missle)
            
            for PlayerMissle in HouseShoot:
                if (PlayerMissle.hitsShape(Enemy) and Enemy.AttackCD > 10):
                    Enemy.EnemyHealth -= 25
                    Enemy.AttackCD = 0
                    Enemy.fill='red'
                    HouseShoot.remove(PlayerMissle)
                    
            if (Enemy.hitsShape(Attack1) and Enemy.AttackCD > 10):
                if (app.PotBuff > 0):
                    Enemy.EnemyHealth -= app.Damage
                if (app.PotBuff <= 0):
                    Enemy.EnemyHealth -= app.Damage + 10
                
                Enemy.AttackCD = 0
                Enemy.fill='red'
            
            if (Enemy.hitsShape(player) and app.damageTick >= 5):
                playerhealthBar(2)
                app.damageTick = 0
                player.fill = 'red'
                
            if (Enemy.hitsShape(Energy) and app.Energy == 1):
                Enemy.EnemyHealth -= 0.5
    
            
            if (Enemy.AttackCD == 5 and Enemy.EnemyType == 0):
                Enemy.fill=gradient('red', 'black', 'black')
                
            if (Enemy.AttackCD == 5 and Enemy.EnemyType == 1):
                Enemy.fill=gradient('blue', 'black', 'black')
                
            if (Enemy.AttackCD == 5 and Enemy.EnemyType == 2):
                Enemy.fill=gradient('green', 'black', 'black')
                
            if (Enemy.AttackCD == 5 and Enemy.EnemyType == 3):
                Enemy.fill=gradient('yellow', 'gold', 'black', 'black')
                
            if (Enemy.AttackCD == 5 and Enemy.EnemyType == 4):
                Enemy.fill=gradient('lime', 'green', 'black')
                
            if (Enemy.AttackCD == 5 and Enemy.EnemyType == 5):
                Enemy.fill=gradient('lime', 'green', 'black')
                
            if (Enemy.EnemyHealth <= 0):
                if (Enemy.EnemyType == 4):
                    Poison = Circle(Enemy.centerX, Enemy.centerY, 25, fill=gradient('orange', 'darkorange', 'tomato', 'orangered'), border='black')
                    Poison.lifetime = random.randint(300, 450)
                    BossPoison.add(Poison)
                    
                    
                if (Enemy.EnemyType == 5):
                    Poison = Circle(Enemy.centerX, Enemy.centerY, 25, fill=gradient('orange', 'darkorange', 'tomato', 'orangered'), border='black')
                    Poison.lifetime = 100
                    BossPoison.add(Poison)
                    
                    
                EG.remove(Enemy)
                app.gold += random.randint(1, 5)
                app.gold += app.ShopkeeperBuffGold
                
                
                
                if (Enemy.EnemyType == 3):
                    app.gold += random.randint(10, 25)
                    
                if (app.BossSpawned == 0 or app.BossHP2 <= 0):
                    app.enemysleft -= 1
            
            if (Enemy.hitsShape(HouseCheck)):
                healthBar(2)
            
                app.random1 = random.randint(1,2)
                if (app.random1 == 1):
                    Enemy.centerX = 380
                    Enemy.centerY = 380
                if (app.random1 == 2):
                    Enemy.centerX = 30
                    Enemy.centerY = 50
    
    
    if (app.knifetimer > 0 and app.knifetimer < 10):
        if (app.currentdirection == 1):
            Attack2.rotateAngle += 8
            Attack1.rotateAngle += 8
            Attack1.centerX = player.centerX + 24
            Attack2.centerX = player.centerX + 20
            Attack1.centerY = player.centerY - 2
            Attack2.centerY = player.centerY + 1
        if (app.currentdirection == 0):
            Attack2.rotateAngle -= 8
            Attack1.rotateAngle -= 8
            Attack1.centerX = player.centerX - 24
            Attack2.centerX = player.centerX - 20
            Attack1.centerY = player.centerY + 2
            Attack2.centerY = player.centerY - 1
        
    if (app.knifetimer <= 0):
        Attack1.centerX = 1000
        Attack2.centerX = 1000

def Boss2Attack():
    app.BossAttack2 += 1
    app.BossIsAttacking -= 1
    
    if (app.BossIsAttacking == 45):
        EnemyX = Star(Boss2.centerX, Boss2.centerY, 15, 8, fill=gradient('lime', 'green', 'black'))
        EnemyX.EnemyType = 5
        EnemyX.EnemyHealth = 100
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
    
    if (app.BossIsAttacking == 30):
        EnemyX = Star(Boss2.centerX, Boss2.centerY, 15, 8, fill=gradient('lime', 'green', 'black'))
        EnemyX.EnemyType = 5
        EnemyX.EnemyHealth = 100
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
    if (app.BossIsAttacking == 15):
        EnemyX = Star(Boss2.centerX, Boss2.centerY, 15, 8, fill=gradient('lime', 'green', 'black'))
        EnemyX.EnemyType = 5
        EnemyX.EnemyHealth = 100
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
    
    for BM2 in MovementGroup:
        if (BM2.Type == 1):
            BM2.centerY += 5
        
        if (BM2.Type == 2):
            BM2.centerX += 5
            
        if (BM2.Type == 3):
            BM2.centerY -= 5
            
        if (BM2.Type == 4):
            BM2.centerX -= 5
            
        if (BM2.Type == 5):
            BM2.centerY += 5
            BM2.centerX += 5
        
        if (BM2.Type == 6):
            BM2.centerX += 5
            BM2.centerY -= 5
            
        if (BM2.Type == 7):
            BM2.centerY -= 5
            BM2.centerX -= 5
            
        if (BM2.Type == 8):
            BM2.centerX -= 5
            BM2.centerY += 5
    
    if (app.BossAttack2 >= 100):
        app.BossAttack2 = 0
        app.IsAttacking = random.randint(1, 4)
        
        if (app.IsAttacking == 1):
            app.BossIsAttacking = 50
            
        if (app.IsAttacking == 2):
            app.BossStopCD2 = 10
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 1
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 2
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 3
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 4
            MovementGroup.add(BM2)
            
        if (app.IsAttacking == 3):
            app.BossStopCD2 = 10
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 5
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 6
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 7
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 8
            MovementGroup.add(BM2)
            
        if (app.IsAttacking == 4):
            app.BossStopCD2 = 10
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 1
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 2
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 3
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 4
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 5
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 6
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 7
            MovementGroup.add(BM2)
            
            BM2 = Circle(Boss2.centerX, Boss2.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
            BM2.Type = 8
            MovementGroup.add(BM2)
    
    
    
    
    
    
    
    
    
def CallCircle():
    
    drawLine.x1 = TestCircle.centerX
    drawLine.y1 = TestCircle.centerY
    drawLine.x2 = Tracer2.centerX
    drawLine.y2 = Tracer2.centerY
    
    if (drawLine.hitsShape(Tracer2)):
        app.MoveAgain == 0
        print('' + str(app.MoveAgain))
    
    if (drawLine.hitsShape(House)):
        Tracer2.centerX = random.randint(30 , 370)
        Tracer2.centerY = random.randint(70, 370)
        app.MoveAgain == 1
        
        
def BossMove2():    
    BossY = Boss2.centerY - Tracer2.centerY
    BossX = Boss2.centerX - Tracer2.centerX
    
    if (app.MoveAgain == 1):
        TestCircle.visible = False
        TestCircle.centerX = Boss2.centerX
        TestCircle.centerY = Boss2.centerY
        CallCircle()
        
    
    if (Boss2.hitsShape(House) and app.MoveTo == 0):
        app.MoveTo += 1
        #Tracer2.centerX = random.randint(30 , 370)
        #Tracer2.centerY = random.randint(70, 370)
        
        
    if (app.MoveTo == 0):
        if (BossX > 0 and app.BossStopCD2 <= 0):
            Boss2.centerX -= 1
        if (BossX < 0 and app.BossStopCD2 <= 0):
            Boss2.centerX += 1
        if (BossY > 0 and app.BossStopCD2 <= 0):
            Boss2.centerY -= 1
        if (BossY < 0 and app.BossStopCD2 <= 0):
            Boss2.centerY += 1
    
    if (app.MoveTo == 1):
        BossY = Boss2.centerY - Tracer3.centerY
        BossX = Boss2.centerX - Tracer3.centerX
        
        if (BossX > 0 and app.BossStopCD2 <= 0):
            Boss2.centerX -= 1
        if (BossX < 0 and app.BossStopCD2 <= 0):
            Boss2.centerX += 1
        if (BossY > 0 and app.BossStopCD2 <= 0):
            Boss2.centerY -= 1
        if (BossY < 0 and app.BossStopCD2 <= 0):
            Boss2.centerY += 1
    
    
    
    if (Boss2.centerX == Tracer3.centerX and Boss2.centerY == Tracer3.centerY and app.MoveTo == 1):
        app.BossStopCD2 = 10
        app.MoveTo = 0
        app.MoveAgain = 1
        Tracer3.centerX = Boss2.centerX
        Tracer3.centerY = Boss2.centerY
        
        Tracer2.centerX = random.randint(30 , 370)
        Tracer2.centerY = random.randint(70, 370)
        
        
        
    if (Boss2.centerX == Tracer2.centerX and Boss2.centerY == Tracer2.centerY):
        app.BossStopCD2 = 10
        Tracer3.centerX = Boss2.centerX
        Tracer3.centerY = Boss2.centerY
        
        Tracer2.centerX = random.randint(30 , 370)
        Tracer2.centerY = random.randint(70, 370)


def BossAlive():
    app.BossShootCD -= 1
    app.BossStopCD -= 1
    app.BossAttack -= 1
    
    if (app.BossAttack <= 0):
        bossAttack()
        app.BossAttack = 450
        
        
    if (app.BossShootCD <= 0):
        BM = Circle(Boss.centerX, Boss.centerY, 5, fill=gradient('red', 'orange', 'red', start='center'), border='black', borderWidth=2)
        bossfire(BM)
        BM.DeltaX = BM.BestX - BM.centerX
        BM.DeltaY = BM.BestY - BM.centerY
        BM.TargetDir = math.atan2(BM.DeltaY, BM.DeltaX)
        BM.XVel = math.cos(BM.TargetDir) * 5
        BM.YVel = math.sin(BM.TargetDir) * 5
        BossProjectile.add(BM)
        app.BossShootCD = 50
            
    if (Boss.centerX == 35 and Boss.centerY == 75):
        if (Tracer.centerX == 35):
            app.BossStopCD = 10
        Tracer.centerX = 355
    
    if (Boss.centerX == 355 and Boss.centerY == 75):
        if (Tracer.centerY == 75):
            app.BossStopCD = 10
        Tracer.centerY = 355
        
    if (Boss.centerX == 355 and Boss.centerY == 355):
        if (Tracer.centerX == 355):
            app.BossStopCD = 10
        Tracer.centerX = 35
        
    if (Boss.centerX == 35 and Boss.centerY == 355):
        if (Tracer.centerY == 355):
            app.BossStopCD = 10
        Tracer.centerY = 75
    
    BossY = Boss.centerY - Tracer.centerY
    BossX = Boss.centerX - Tracer.centerX
    if (BossX > 0 and app.BossStopCD <= 0):
        Boss.centerX -= 5
    if (BossX < 0 and app.BossStopCD <= 0):
        Boss.centerX += 5
    if (BossY > 0 and app.BossStopCD <= 0):
        Boss.centerY -= 5
    if (BossY < 0 and app.BossStopCD <= 0):
        Boss.centerY += 5
        
        
def bossAttack():
    app.BossRandomAttack = random.randint(1, 3)
    print('Boss Attacked')
    
    if (app.BossRandomAttack == 1):
        Boss.StopCD = 10
        
        EnemyX = Star(200, 100, 15, 8, fill=gradient('blue', 'black', 'black'))
        EnemyX.EnemyType = 1
        EnemyX.EnemyHealth = 100 + (25 * app.wave)
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
        EnemyX = Star(350, 300, 15, 8, fill=gradient('blue', 'black', 'black'))
        EnemyX.EnemyType = 1
        EnemyX.EnemyHealth = 100 + (25 * app.wave)
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
        EnemyX = Star(50, 300, 15, 8, fill=gradient('blue', 'black', 'black'))
        EnemyX.EnemyType = 1
        EnemyX.EnemyHealth = 100 + (25 * app.wave)
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
    
    if (app.BossRandomAttack == 2):
        Poison = Circle(random.randint(100, 300), 100, 25, fill=gradient('orange', 'darkorange', 'tomato', 'orangered'), border='black')
        Poison.lifetime = random.randint(300, 450)
        BossPoison.add(Poison)
        
        Poison = Circle(random.randint(100, 300), 335, 25, fill=gradient('orange', 'darkorange', 'tomato', 'orangered'), border='black')
        Poison.lifetime = random.randint(300, 450)
        BossPoison.add(Poison)
        
        Poison = Circle(80, random.randint(100, 300), 25, fill=gradient('orange', 'darkorange', 'tomato', 'orangered'), border='black')
        Poison.lifetime = random.randint(300, 450)
        BossPoison.add(Poison)
    
    if (app.BossRandomAttack == 3):
        EnemyX = Star(200, 70, 15, 8, fill=gradient('green', 'black', 'black'))
        EnemyX.EnemyType = 2
        EnemyX.EnemyHealth = 10
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
        EnemyX = Star(50, 175, 15, 8, fill=gradient('green', 'black', 'black'))
        EnemyX.EnemyType = 2
        EnemyX.EnemyHealth = 10
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
        EnemyX = Star(350, 175, 15, 8, fill=gradient('green', 'black', 'black'))
        EnemyX.EnemyType = 2
        EnemyX.EnemyHealth = 10
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
        EnemyX = Star(115, 370, 15, 8, fill=gradient('green', 'black', 'black'))
        EnemyX.EnemyType = 2
        EnemyX.EnemyHealth = 10
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
        EnemyX = Star(385, 370, 15, 8, fill=gradient('green', 'black', 'black'))
        EnemyX.EnemyType = 2
        EnemyX.EnemyHealth = 10
        EnemyX.AttackCD = 0
        EG.add(EnemyX)
        
def bossfire(Object):
    Object.ScanX = 0
    Object.ScanY = 0
    Object.ScanTotal = 0
    Object.BestX = 0
    Object.BestY = 0 
    Object.BestScanTotal = 999999
        
    for player in Player:
        Object.ScanX = player.centerX - player.centerX
        Object.ScanY = player.centerY - player.centerY
        
        #Change to absolute values for scan value
        
        if (Object.ScanX < 0):
            if (Object.ScanY < 0):
                Object.ScanTotal = (Object.ScanX * -1) + (Object.ScanY * -1)
            
            else:
                Object.ScanTotal = (Object.ScanX * -1) + (Object.ScanY)
        else:
            if (Object.ScanY < 0):
                    Object.ScanTotal = (Object.ScanX) + (Object.ScanY * -1)
            
            else:
                Object.ScanTotal=(Object.ScanX) + (Object.ScanY)
        
        if (Object.ScanTotal < Object.BestScanTotal):
            Object.BestX = player.centerX
            Object.BestY = player.centerY
            Object.BestScanTotal = Object.ScanTotal
            
            
def SpawnShopkeeper():
    app.random2 = random.randint(1,4)
    app.SpawnShopkeeper += 10
    print('' + str(app.random2))
    
    if (app.wave > 20):
        app.SpawnShopkeeper = 30
    
    if (app.SpawnShopkeeper == 30):
        app.random2 == 0
        Shopkeeper.fill = 'red'
        Shopkeeper.border = 'maroon'
        ShopkeeperLabel.fill = 'orange'
        ShopkeeperSelling.fill = 'black'
        app.ShopkeeperLifetime = 1000
        
        app.random3 = random.randint (1, 5)
        
        if (app.random3 == 1):
            ShopkeeperLabel.value = 'Click to Trade 25g'
            ShopkeeperSelling.value = 'and gain +5 Damage'
        
        if (app.random3 == 2):
            ShopkeeperLabel.value = 'Click to Trade 75g'
            ShopkeeperSelling.value = 'Add/Upgrade a Permanent Turret'
            
        if (app.random3 == 3):
            ShopkeeperLabel.value = 'Click to Trade 50g'
            ShopkeeperSelling.value = '+1 Gold on Kill'
        
        if (app.random3 == 4):
            ShopkeeperLabel.value = 'Click to Trade 25g'
            ShopkeeperSelling.value = 'Regen 2HP per Second'
            
        if (app.random3 == 5):
            ShopkeeperLabel.value = 'Click to Trade 100g'
            ShopkeeperSelling.value = 'Add an Energy Shield around the house'
            
        app.SpawnShopkeeper == 0
        
    
    if (app.random2 == 2):
        Shopkeeper.fill = 'red'
        Shopkeeper.border = 'maroon'
        ShopkeeperLabel.fill = 'orange'
        ShopkeeperSelling.fill = 'black'
        app.ShopkeeperLifetime = 1000
        
        app.random3 = random.randint (1, 5)
        
        if (app.random3 == 1):
            ShopkeeperLabel.value = 'Click to Trade 25g'
            ShopkeeperSelling.value = 'and gain +5 Damage'
        
        if (app.random3 == 2):
            ShopkeeperLabel.value = 'Click to Trade 75g'
            ShopkeeperSelling.value = 'Add/Upgrade a Permanent Turret'
    
        if (app.random3 == 3):
            ShopkeeperLabel.value = 'Click to Trade 50g'
            ShopkeeperSelling.value = '+1 Gold on Kill'
        
        if (app.random3 == 4):
            ShopkeeperLabel.value = 'Click to Trade 25g'
            ShopkeeperSelling.value = 'Regen 2HP per Second'
        
        if (app.random3 == 5):
            ShopkeeperLabel.value = 'Click to Trade 100g'
            ShopkeeperSelling.value = 'Add an Energy Shield around the house'

def turretShoot(Object):
    Object.ScanX = 0
    Object.ScanY = 0
    Object.ScanTotal = 0
    Object.BestX = 0
    Object.BestY = 0 
    Object.BestScanTotal = 999999
        
    for Enemy in EG:
        Object.ScanX = Enemy.centerX - Object.centerX
        Object.ScanY = Enemy.centerY - Object.centerY
        
        #Change to absolute values for scan value
        
        if (Object.ScanX < 0):
            if (Object.ScanY < 0):
                Object.ScanTotal = (Object.ScanX * -1) + (Object.ScanY * -1)
            
            else:
                Object.ScanTotal = (Object.ScanX * -1) + (Object.ScanY)
        else:
            if (Object.ScanY < 0):
                    Object.ScanTotal = (Object.ScanX) + (Object.ScanY * -1)
            
            else:
                Object.ScanTotal=(Object.ScanX) + (Object.ScanY)
        
        if (Object.ScanTotal < Object.BestScanTotal):
            Object.BestX = Enemy.centerX
            Object.BestY = Enemy.centerY
            Object.BestScanTotal = Object.ScanTotal
    
    
    
    
def spawnEnemy():
    if (app.wave >= 10 and app.wave < 20 and app.enemys > 0):
        app.random = random.randint(1,5)
        print("" + str(app.random))
        if (app.random == 1 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        if (app.random == 3 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
        
        if (app.random == 2 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('lime', 'green', 'black'))
            EnemyX.EnemyType = 4
            EnemyX.EnemyHealth = 100
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        if (app.random == 4 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('blue', 'black', 'black'))
            EnemyX.EnemyType = 1
            EnemyX.EnemyHealth = 100 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
            
     
    if (app.wave >= 21 and app.enemys > 0):
        app.random = random.randint(1,5)
        print("" + str(app.random))
        if (app.random == 1 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        if (app.random == 3 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
        
        if (app.random == 2 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('lime', 'green', 'black'))
            EnemyX.EnemyType = 4
            EnemyX.EnemyHealth = 100
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        if (app.random == 4 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('blue', 'black', 'black'))
            EnemyX.EnemyType = 1
            EnemyX.EnemyHealth = 100 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
            
            
    if (app.wave >= 5 and app.wave < 10 and app.enemys > 0):
        app.random = random.randint(1,5)
        print("" + str(app.random))
        if (app.random == 1 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        if (app.random == 3 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
        
        if (app.random == 2 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 50 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        if (app.random == 4 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('blue', 'black', 'black'))
            EnemyX.EnemyType = 1
            EnemyX.EnemyHealth = 100 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
            
        
    if (app.wave < 5 and app.enemys > 0):
        app.random = random.randint(1,3)
        if (app.random == 1 and app.enemys > 0):
            EnemyX = Star(30, 50, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 75 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)

        
        if (app.random == 2 and app.enemys > 0):
            EnemyX = Star(380, 380, 15, 8, fill=gradient('red', 'black', 'black'))
            EnemyX.EnemyType = 0
            EnemyX.EnemyHealth = 50 + (25 * app.wave)
            EnemyX.AttackCD = 0
            app.enemys -= 1
            EnemysLabel.value = "Enemys Left: " + str(app.enemys)
        
            EG.add(EnemyX)
        
def healthBar(HealthLost): #Healthbar Updater
    if (app.currentHealth > 1):
        app.hptest = app.currentHealth
        app.hptest -= HealthLost
        if (app.hptest <= 0):
            app.currentHealth = 0
        else:
            app.currentHealth -= HealthLost
            HealthBar.width = app.currentHealth
        
    elif (app.currentHealth <= 1):
        HealthBar.fill='black'
        GameOver()
        
    if (app.currentHealth > 100):
        app.currentHealth = 100
        
        
def playerhealthBar(HealthLost): #Player Healthbar Updater
    if (app.playerHealth > 1):
            app.playerHealth -= HealthLost
            if (app.playerHealth <= 0):
                PlayerHealthBar.fill='black'
                playerDied()
                
            elif (app.playerHealth > 0):
                PlayerHealthBar.width = app.playerHealth
                app.died = 0
        
    elif (app.playerHealth <= 1):
        PlayerHealthBar.fill='black'
        playerDied()
        
    if (app.playerHealth > 50):
        app.playerHealth = 50   

def playerDied():
    if (app.died == 0):
        player.centerX = 200
        player.centerY = 200
        app.died = 1
        if (app.Difficulty > 0):
            app.respawnTime = 100 + (app.Difficulty * 10)
        else:
            app.respawnTime = 100

def onMousePress(mouseX, mouseY): #Mouse Check

    Clicker.centerX = mouseX
    Clicker.centerY = mouseY
    CheckLocation()
    Attack()
    
def Attack():
    if (app.playerHealth <= 0):
        print('Failed Attack')
        
    else:    
        app.currentHealth - 10
        if (app.knifetimer <= 0):
            if (app.direction == 1):
                Attack1.centerX = player.centerX + 24
                Attack2.centerX = player.centerX + 20
                Attack1.centerY = player.centerY - 2
                Attack2.centerY = player.centerY + 1
                Attack1.fill=gradient('gray', 'lightgray', 'gray')
                Attack2.fill='black'
                Attack1.rotateAngle=50
                Attack2.rotateAngle=50
                app.currentdirection = 1
            
            if (app.direction == 0):
                Attack1.centerX = player.centerX - 24
                Attack2.centerX = player.centerX - 20
                Attack1.centerY = player.centerY + 2
                Attack2.centerY = player.centerY - 1
                Attack1.fill=gradient('gray', 'lightgray', 'gray')
                Attack2.fill='black'
                Attack1.rotateAngle=310
                Attack2.rotateAngle=310
                app.currentdirection = 0
            #Attack1 = Arc(player.centerX + 8, player.centerY + 5, 20, 60, 0, 90, rotateAngle=50, fill=gradient('gray', 'lightgray', 'gray'))
            #Attack2 = Rect(player.centerX + 4, player.centerY + 5, 4, 9, rotateAngle=50)
            app.knifetimer = 10
        
def onKeyHold(keys): #Player Movement and Key Detection
    if ('a' in keys):
        player.centerX -= playerMovement
        app.direction = 0
        if (player.hitsShape(wall)):
            player.centerX += 4
            
        if (player.hitsShape(HouseCheck)):
            player.centerX += 4
        
    if ('d' in keys):
        player.centerX += playerMovement
        app.direction = 1
        if (player.hitsShape(wall)):
            player.centerX -= 4
        if (player.hitsShape(HouseCheck)):
            player.centerX -= 4
    
    if ('w' in keys):
        player.centerY -= playerMovement
        
        if (player.hitsShape(wall)):
            player.centerY += 4
        if (player.hitsShape(HouseCheck)):
            player.centerY += 4
        
    if ('s' in keys):
        player.centerY += playerMovement
        
        if (player.hitsShape(wall)):
            player.centerY -= 4
        if (player.hitsShape(HouseCheck)):
            player.centerY -= 4
            
    if ('space' in keys):
        Attack()
            
    if ('o' in keys and app.turretsLeft >= 1 and app.cooldown > 10):
        app.cooldown = 0
        app.turretsLeft -= 1
        Turret = Circle(player.centerX, player.centerY, 10, border='grey', fill='lightGrey')
        Turret.ShootCD = 1
        Turret.Lifespan = 1000
        TurretsG.add(Turret)
        
        TurretLabel1 = Label("Health: ", player.centerX, player.centerY - 15, fill="black")
        TurretLabel1.Lifespan = 1000
        TurretLabel.add(TurretLabel1)
        
        Turret1 = Rect(player.centerX - 5, player.centerY - 5, 10, 10, fill='red')
        Turret1.Lifespawn = 1000
        TurretsG1.add(Turret1)
        
def CheckLocation():
    if (Clicker.hitsShape(StartScreen10)):
        paused1 = 0
        StartScreen1.visible=False
        StartScreen2.visible=False
        StartScreen3.visible=False
        StartScreen4.visible=False
        StartScreen5.visible=False
        StartScreen6.visible=False
        StartScreen7.visible=False
        StartScreen8.visible=False
        StartScreen9.visible=False
        StartScreen10.visible=False
        StartScreen11.visible=False
        Clicker.centerX = 85
        Clicker.centerY = 97
        
    if (Clicker.hitsShape(HouseCheck)):
        app.paused1 = 1
        app.InShop = 1
        
    if (Clicker.hitsShape(ShopExit)):
        app.paused1 = 0
        app.stepsPerSecond = 35
        app.InShop = 0
        
    if (Clicker.hitsShape(Shopkeeper) and app.ShopkeeperLifetime > 0):
        if (app.random3 == 1 and app.gold >= 25):
            app.Damage += 5
            app.gold -= 25
            app.ShopkeeperLifetime -= 10000
        
        if (app.random3 == 2 and app.gold >= 75 and app.turretUpgrade < 4):
            app.gold -= 75
            HouseTurret.border = 'red'
            
            if (app.turretUpgrade == 4):
                app.TurretCooldown = 10
                
            if (app.turretUpgrade == 3):
                app.TurretCooldown = 20
                app.turretUpgrade += 1
                
            if (app.turretUpgrade == 2):
                app.TurretCooldown = 30
                app.turretUpgrade += 1
                
            if (app.turretUpgrade == 1):
                app.TurretCooldown = 40
                app.turretUpgrade += 1
                
            if (app.turretUpgrade == 0):
                app.turretUpgrade += 1
                
                
            app.ShopkeeperLifetime -= 10000
            
        if (app.random3 == 3 and app.gold >= 50 and app.ShopkeeperBuffGold == 0):
            app.ShopkeeperBuffGold += 1
            app.gold -= 50
            app.ShopkeeperLifetime -= 10000
        
        if (app.random3 == 4 and app.gold >= 50 and app.ShopkeeperBuffRegen == 0):
            app.ShopkeeperBuffRegen += 1
            app.gold -= 50
            app.ShopkeeperLifetime -= 10000
        
        if (app.random3 == 5 and app.gold >= 100 and app.Energy == 0):
            app.Energy = 1
            Energy.visible=True
            app.gold -= 100
            app.ShopkeeperLifetime -= 10000

        #if (app.random3 == 1):
            #ShopkeeperLabel.value = 'Click to Trade 50g'
            #ShopkeeperSelling.value = 'for a Random Weapon Upgrade'
        
        #if (app.random3 == 2):
            #ShopkeeperLabel.value = 'Click to Trade 75g'
            #ShopkeeperSelling.value = 'for a Random Weapon Upgrade'
    
        #if (app.random3 == 3):
            #ShopkeeperLabel.value = 'Click to Trade 50g'
            #ShopkeeperSelling.value = '+1 Gold on Kill'
        
        #if (app.random3 == 4):
            #ShopkeeperLabel.value = 'Click to Trade 25g'
            #ShopkeeperSelling.value = 'Regen 1HP per Second'
        
    if (app.paused1 == 1 and app.InShop == 1):    
        if (Clicker.hitsShape(CShopBase) and app.gold >= 5):
            healthBar(-2)
            app.gold -= 5
        
        if (Clicker.hitsShape(CShopDamage) and app.gold >= 15):
            app.gold -= 15
            app.Damage += 2
        
        if (Clicker.hitsShape(CShopTurret) and app.gold >= 25):
            app.gold -= 25
            app.turretsLeft += 1
        
        if (Clicker.hitsShape(CShopPot) and app.gold >= 20):
            app.gold -= 20
            app.PotBuff = 1050
            
            
def GamePaused():
    if (app.paused1 == 1):
        #BG
        ShopBG.fill=gradient('white', 'lightGrey')
        ShopBG.border=gradient('black', 'grey', 'lightgrey', 'grey', 'black')
    
        #Bank Name
        ShopName.fill=gradient('darkgoldenrod', 'goldenrod', 'darkgoldenrod')
        ShopName.border='black'
        ShopName.value="BANK"
    
        #Exit Button
        ShopExit.fill=gradient('crimson', 'firebrick')
        ShopExit.border=gradient('dimGrey', 'black')
        ShopExitL.value="EXIT"
    
        #Base HP Cost
        CShopBase.fill=gradient('crimson', 'firebrick')
        CShopBase.border=gradient('dimGrey', 'black')
        CShopBaseL.value="Cost: 5g"
        
        #Base HP Display
        DShopBase.fill=gradient('dimGrey', 'black')
        DShopBaseL.value="Heal +2 Base HP"
    
        #Damage Upgrade Cost
        CShopDamage.fill=gradient('crimson', 'firebrick')
        CShopDamage.border=gradient('dimGrey', 'black')
        CShopDamageL.value="Cost:15g"
    
        #Damage Display
        DShopDamage.fill=gradient('dimGrey', 'black')
        DShopDamageL.value="Add +2 Damage"
        DShopDamageL2.value="to your sword"
    
        #Turret Cost
        CShopTurret.fill=gradient('crimson', 'firebrick')
        CShopTurret.border=gradient('dimGrey', 'black')
        CShopTurretL.value="Cost: 25g"
    
        #Turret Display
        DShopTurret.fill=gradient('dimGrey', 'black')
        DShopTurretL.value="Placeable turret lasts"
        DShopTurretL2.value="for 30s (press O)"
                
        #Potion Cost
        CShopPot.fill=gradient('crimson', 'firebrick')
        CShopPot.border=gradient('dimGrey', 'black')
        CShopPotL.value="Cost: 20g"
    
        #Potion Display
        DShopPot.fill=gradient('dimGrey', 'black')
        DShopPotL.value="Do +10 Damage"
        DShopPotL2.value="for 30s"
    
    
    
    
    if (app.paused1 == 0):
        #BG
        ShopBG.fill=None
        ShopBG.border=None
    
        #Bank Name
        ShopName.fill=None
        ShopName.border=None
        ShopName.value=""
    
        #Exit Button
        ShopExit.fill=None
        ShopExit.border=None
        ShopExitL.value=""
    
        #Base HP Cost
        CShopBase.fill=None
        CShopBase.border=None
        CShopBaseL.value=""
    
        #Base HP Display
        DShopBase.fill=None
        DShopBaseL.value=""
    
        #Damage Upgrade Cost
        CShopDamage.fill=None
        CShopDamage.border=None
        CShopDamageL.value=""
    
        #Damage Display
        DShopDamage.fill=None
        DShopDamageL.value=""
        DShopDamageL2.value=""
    
        #Turret Cost
        CShopTurret.fill=None
        CShopTurret.border=None
        CShopTurretL.value=""
    
        #Turret Display
        DShopTurret.fill=None
        DShopTurretL.value=""
        DShopTurretL2.value=""
    
        #Potion Cost
        CShopPot.fill=None
        CShopPot.border=None
        CShopPotL.value=""
    
        #Potion Display
        DShopPot.fill=None
        DShopPotL.value=""
        DShopPotL2.value=""
cmu_graphics.run()