import pygame
import sys
import random
import math

# পাইগেম চালু করা
pygame.init()

# স্ক্রিনের সাইজ ও শিরোনাম
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Real Gun Fire - Shooting Game")

# রঙের কোড (RGB)
NIGHT_SKY = (15, 15, 30)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
GUN_GRAY = (100, 100, 110)

clock = pygame.time.Clock()

# --- ১. পিস্তলের পজিশন ---
gun_base_x = SCREEN_WIDTH // 2
gun_base_y = SCREEN_HEIGHT - 20

# --- ২. গুলি এবং শত্রুর লিস্ট ---
bullets = []  # প্রতিটি গুলির পজিশন এবং কোণ [x, y, angle_x, angle_y]
enemies = []  # শত্রুদের ডাটা [{"x": x, "y": y, "speed": speed}]


# শত্রু তৈরি করার ফাংশন
def spawn_enemy():
    ex = random.randint(50, SCREEN_WIDTH - 50)
    ey = random.randint(-100, -40)
    espeed = random.uniform(2, 4)
    enemies.append({"x": ex, "y": ey, "speed": espeed})


# শুরুতে ৪টি শত্রু তৈরি রাখা
for _ in range(4):
    spawn_enemy()

# স্কোর এবং গেম ওভার ট্র্যাকিং
score = 0
lives = 1000000
font = pygame.font.SysFont("Arial", 25)
game_over_font = pygame.font.SysFont("Arial", 55)
game_over = False

# --- প্রধান গেম লুপ ---
while True:
    screen.fill(NIGHT_SKY)

    # মাউসের বর্তমান পজিশন
    mouse_x, mouse_y = pygame.mouse.get_pos()

    # পিস্তল থেকে মাউসের দূরত্বের কোণ (Angle) হিসাব করা (Trigonometry)
    dx = mouse_x - gun_base_x
    dy = mouse_y - gun_base_y
    angle = math.atan2(dy, dx)  # পাইগেমের কোণ নির্ণয়

    # ইভেন্ট চেক করা
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # মাউস ক্লিক করলে পিস্তল থেকে গুলি বের হবে
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            if event.button == 1:  # Left Click
                # গুলির গতিপথের দিক নির্ধারণ
                b_speed = 15
                bx_speed = math.cos(angle) * b_speed
                by_speed = math.sin(angle) * b_speed
                # পিস্তলের মুখ থেকে গুলি শুরু করা
                bullets.append([gun_base_x, gun_base_y, bx_speed, by_speed])

    if not game_over:
        # ৩. গুলির পজিশন আপডেট (গুলি মাউসের দিকে ছুটে যাবে)
        for bullet in bullets[:]:
            bullet[0] += bullet[2]  # X অক্ষ বরাবর মুভমেন্ট
            bullet[1] += bullet[3]  # Y অক্ষ বরাবর মুভমেন্ট
            # স্ক্রিনের বাইরে গেলে গুলি ডিলিট করা
            if bullet[1] < 0 or bullet[0] < 0 or bullet[0] > SCREEN_WIDTH:
                bullets.remove(bullet)

        # ৪. শত্রুদের মুভমেন্ট এবং বাউন্ডারি চেক
        for enemy in enemies[:]:
            enemy["y"] += enemy["speed"]

            # শত্রু যদি নিচে মাটিতে চলে যায়, তবে জীবন (Life) কমবে
            if enemy["y"] > SCREEN_HEIGHT - 40:
                enemies.remove(enemy)
                lives -= 1
                spawn_enemy()
                if lives <= 0:
                    game_over = True

        # ৫. কোলিশন বা গুলি দিয়ে শত্রু ধ্বংস করার লজিক
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                # শত্রু এবং গুলির ভেতরের দূরত্ব মাপা
                dist = math.sqrt((bullet[0] - enemy["x"]) ** 2 + (bullet[1] - enemy["y"]) ** 2)
                if dist < 25:  # ২৫ পিক্সেলের কাছাকাছি আসলে হিট ধরা হবে
                    if bullet in bullets:
                        bullets.remove(bullet)
                    if enemy in enemies:
                        enemies.remove(enemy)
                    score += 50
                    spawn_enemy()

        # --- ৬. স্ক্রিনে বন্দুক ও অবজেক্ট আঁকা (Drawing) ---

        # শত্রু ড্রোন আঁকা (লাল ও কমলা রঙের রোবট চোখ)
        for enemy in enemies:
            pygame.draw.circle(screen, RED, (int(enemy["x"]), int(enemy["y"])), 20)
            pygame.draw.circle(screen, ORANGE, (int(enemy["x"]), int(enemy["y"])), 10)

        # লেজার গুলিগুলো আঁকা
        for bullet in bullets:
            pygame.draw.circle(screen, ORANGE, (int(bullet[0]), int(bullet[1])), 5)

        # 🔫 পিস্তল বা গান ব্যারেল আঁকা (মাউসের দিকে ঘুরবে)
        gun_length = 60
        gun_end_x = gun_base_x + math.cos(angle) * gun_length
        gun_end_y = gun_base_y + math.sin(angle) * gun_length
        pygame.draw.line(screen, GUN_GRAY, (gun_base_x, gun_base_y), (gun_end_x, gun_end_y), 15)  # পিস্তলের নল
        pygame.draw.circle(screen, WHITE, (gun_base_x, gun_base_y), 20)  # পিস্তলের বেইজ বা হাতল

        # স্কোর এবং লাইভস (Lives) দেখানো
        score_text = font.render(f"Score: {score}", True, WHITE)
        lives_text = font.render(f"Lives: {lives}", True, RED)
        screen.blit(score_text, (20, 20))
        screen.blit(lives_text, (SCREEN_WIDTH - 120, 20))

    else:
        # গем ওভার স্ক্রিন
        go_text = game_over_font.render("GAME OVER - BASE DESTROYED", True, RED)
        final_score = font.render(f"Your Final Score: {score}", True, WHITE)
        screen.blit(go_text, (60, SCREEN_HEIGHT // 2 - 50))
        screen.blit(final_score, (SCREEN_WIDTH // 3, SCREEN_HEIGHT // 2 + 20))

    pygame.display.flip()
    clock.tick(60)  # ৬০ এফপিএস লক