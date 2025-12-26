<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>憤怒鳥遊戲 - 三豬分散版</title>
    <script type="text/javascript" src="https://cdn.jsdelivr.net/npm/brython@3.10.7/brython.min.js"></script>
    <script type="text/javascript" src="https://cdn.jsdelivr.net/npm/brython@3.10.7/brython_stdlib.js"></script>
    
    <style>
        body { 
            text-align: center; 
            font-family: "Microsoft JhengHei", Arial, sans-serif; 
            background-color: #2c3e50; 
            color: white;
            margin: 0;
            padding: 20px;
        }
        canvas { 
            background: linear-gradient(to bottom, #87CEEB 0%, #E0F6FF 100%); 
            border: 5px solid #34495e; 
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            display: block; 
            margin: 20px auto; 
            touch-action: none; /* 防止手機瀏覽器預設縮放 */
        }
        .scoreboard {
            font-size: 24px;
            background: #34495e;
            display: inline-block;
            padding: 10px 30px;
            border-radius: 50px;
            margin-bottom: 10px;
        }
        .highlight { color: #f1c40f; }
    </style>
</head>
<body onload="brython()">

    <h1>憤怒鳥遊戲 <span class="highlight">Angry Pigs</span></h1>
    
    <div class="scoreboard">
        得分: <span id="score_display" class="highlight">0</span> | 
        剩餘小鳥: <span id="shots_remaining" class="highlight">10</span>
    </div>

    <canvas id="gameCanvas" width="800" height="400"></canvas>

    <p>💡 提示：使用滑鼠按住小鳥向後拉，調整角度與力道後放開即可發射！</p>

    <script type="text/python">
from browser import document, html, timer, window
from random import random

canvas = document["gameCanvas"]
ctx = canvas.getContext("2d")
WIDTH, HEIGHT = 800, 400

# 載入圖片 (對應 Flask 的 static 資料夾)
bird_img = html.IMG(src="/static/images/bird.png")
pig_img = html.IMG(src="/static/images/pig.png")

# 遊戲常數
SLING_X, SLING_Y = 120, 300
MAX_SHOTS = 10

# 遊戲狀態變數
shots_fired = 0
total_score = 0
mouse_down = False
mouse_pos = (SLING_X, SLING_Y)
projectile = None
game_phase = "playing"
game_over_countdown = 0
pigs = []

class Pig:
    def __init__(self):
        self.w, self.h = 40, 40
        self.x, self.y = 0, 0
        self.alive = True
        # 木造建築裝飾塊 (相對座標)
        self.house_blocks = [(0, 40, 120, 15), (0, -10, 15, 50), (105, -10, 15, 50), (0, -25, 120, 15)]

    def draw(self):
        if not self.alive: return
        ctx.fillStyle = "#8B4513" # 鞍褐色
        for rx, ry, rw, rh in self.house_blocks:
            ctx.fillRect(self.x + rx - 40, self.y + ry, rw, rh)
        if pig_img.complete:
            ctx.drawImage(pig_img, self.x, self.y, self.w, self.h)

    def hit(self, px, py):
        # 簡單的碰撞箱偵測
        return self.alive and self.x <= px <= self.x + self.w and self.y <= py <= self.y + self.h

    def relocate(self, other_pigs):
        """ 自動分散演算法：確保三隻豬不重疊 """
        MIN_DIST = 150 # 最小安全間隔
        for _ in range(100): # 嘗試尋找合適位置
            new_x = 450 + random() * (WIDTH - 580)
            new_y = 100 + random() * (HEIGHT - 180)
            
            # 檢查與其他豬的距離
            too_close = any(((new_x - p.x)**2 + (new_y - p.y)**2)**0.5 < MIN_DIST 
                            for p in other_pigs if p is not self)
            
            if not too_close:
                self.x, self.y = new_x, new_y
                break

class Bird:
    def __init__(self, x, y, vx, vy):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.w, self.h = 35, 35
        self.active = True

    def update(self):
        global total_score
        if not self.active: return
        self.vy += 0.35 # 重力效果
        self.x += self.vx
        self.y += self.vy
        
        # 掉落偵測
        if self.y > HEIGHT or self.x > WIDTH or self.x < 0:
            self.active = False
            
        # 碰撞小豬偵測
        for p in pigs:
            if p.hit(self.x + 17, self.y + 17):
                p.alive = False
                total_score += 50
                document["score_display"].text = str(total_score)
                self.active = False
                # 檢查是否全滅，是的話重新刷一波
                if all(not p.alive for p in pigs):
                    timer.set_timeout(init_level, 800)
                break

    def draw(self):
        if bird_img.complete:
            ctx.drawImage(bird_img, self.x, self.y, self.w, self.h)

def init_level():
    global pigs
    pigs = []
    for _ in range(3):
        new_pig = Pig()
        new_pig.relocate(pigs)
        pigs.append(new_pig)

def start_new_game():
    global shots_fired, total_score, projectile, game_phase
    total_score, shots_fired = 0, 0
    document["score_display"].text = "0"
    document["shots_remaining"].text = str(MAX_SHOTS)
    game_phase = "playing"
    init_level()

def get_pos(evt):
    rect = canvas.getBoundingClientRect()
    scale_x, scale_y = canvas.width / rect.width, canvas.height / rect.height
    if hasattr(evt, "touches") and len(evt.touches) > 0:
        tx, ty = evt.touches[0].clientX, evt.touches[0].clientY
    else:
        tx, ty = evt.clientX, evt.clientY
    return (tx - rect.left) * scale_x, (ty - rect.top) * scale_y

def mousedown(evt):
    global mouse_down, mouse_pos
    evt.preventDefault()
    if game_phase == "playing" and projectile is None and shots_fired < MAX_SHOTS:
        mouse_down = True
        mouse_pos = get_pos(evt)

def mousemove(evt):
    global mouse_pos
    if mouse_down: mouse_pos = get_pos(evt)

def mouseup(evt):
    global mouse_down, projectile, shots_fired
    if mouse_down:
        mouse_down = False
        end_pos = get_pos(evt)
        dx, dy = SLING_X - end_pos[0], SLING_Y - end_pos[1]
        projectile = Bird(SLING_X, SLING_Y, dx * 0.25, dy * 0.25)
        shots_fired += 1
        document["shots_remaining"].text = str(MAX_SHOTS - shots_fired)

# 綁定事件
canvas.bind("mousedown", mousedown); window.bind("mousemove", mousemove); window.bind("mouseup", mouseup)
canvas.bind("touchstart", mousedown); canvas.bind("touchmove", mousemove); canvas.bind("touchend", mouseup)

def loop():
    global game_phase, game_over_countdown, projectile
    ctx.clearRect(0, 0, WIDTH, HEIGHT)
    
    # 畫草地裝飾 (簡單色塊)
    ctx.fillStyle = "#2ecc71"
    ctx.fillRect(0, 380, WIDTH, 20)
    
    for p in pigs: p.draw()
    
    # 彈弓發射線與小鳥
    if game_phase == "playing":
        if mouse_down:
            ctx.strokeStyle = "#333"
            ctx.setLineDash([5, 5]) # 虛線效果
            ctx.beginPath(); ctx.moveTo(SLING_X, SLING_Y); ctx.lineTo(mouse_pos[0], mouse_pos[1]); ctx.stroke()
            ctx.setLineDash([]) # 還原實線
            if bird_img.complete:
                ctx.drawImage(bird_img, mouse_pos[0]-17, mouse_pos[1]-17, 35, 35)
        elif projectile is None and shots_fired < MAX_SHOTS:
            if bird_img.complete:
                ctx.drawImage(bird_img, SLING_X-17, SLING_Y-17, 35, 35)

    if projectile:
        projectile.update(); projectile.draw()
        if not projectile.active: projectile = None

    # 結算判定
    if game_phase == "playing" and shots_fired >= MAX_SHOTS and projectile is None:
        game_phase, game_over_countdown = "game_over", 100

    if game_phase == "game_over":
        ctx.fillStyle = "rgba(0,0,0,0.7)"; ctx.fillRect(0,0,WIDTH,HEIGHT)
        ctx.fillStyle = "white"; ctx.font = "bold 40px Arial"; ctx.textAlign = "center"
        ctx.fillText("遊戲結束!", WIDTH//2, HEIGHT//2 - 20)
        ctx.font = "24px Arial"
        ctx.fillText(f"最終得分: {total_score}", WIDTH//2, HEIGHT//2 + 30)
        game_over_countdown -= 1
        if game_over_countdown <= 0: start_new_game()

timer.set_interval(loop, 30)
start_new_game()
    </script>
</body>
</html>
