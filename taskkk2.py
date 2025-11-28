
import pygame
import random
import psycopg2
from aa import bbb  


def create_tables():
    sql_commands = (
        """CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL
        );""",
        """CREATE TABLE IF NOT EXISTS user_score (
            user_id INT REFERENCES users(id),
            score INT DEFAULT 0,
            level INT DEFAULT 1,
            state BYTEA
        );"""
    )
    try:
        config = bbb()
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                for command in sql_commands:
                    cur.execute(command)
            conn.commit()
    except Exception as e:
        print("DB Error:", e)


def get_or_create_user(username):
    config = bbb()
    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id FROM users WHERE username=%s", (username,))
                result = cur.fetchone()
                if result:
                    user_id = result[0]
                    cur.execute("SELECT score, level FROM user_score WHERE user_id=%s", (user_id,))
                    score_data = cur.fetchone()
                    if score_data:
                        score, level = score_data
                    else:
                        score, level = 0, 1
                        cur.execute("INSERT INTO user_score(user_id) VALUES(%s)", (user_id,))
                        conn.commit()
                else:
                    cur.execute("INSERT INTO users(username) VALUES(%s) RETURNING id", (username,))
                    user_id = cur.fetchone()[0]
                    cur.execute("INSERT INTO user_score(user_id) VALUES(%s)", (user_id,))
                    conn.commit()
                    score, level = 0, 1
        return user_id, score, level
    except Exception as e:
        print("DB Error:", e)
        return None, 0, 1


def save_score(user_id, score, level):
    config = bbb()
    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    UPDATE user_score
                    SET score=%s, level=%s
                    WHERE user_id=%s
                """, (score, level, user_id))
                conn.commit()
    except Exception as e:
        print("DB Error:", e)


def snake_game():
    pygame.init()

    w, h = 600, 400
    c = 20
    win = pygame.display.set_mode((w, h))
    pygame.display.set_caption("Snake Game")

    black = (0, 0, 0)
    green = (0, 255, 0)
    red = (255, 0, 0)
    white = (255, 255, 255)

    font = pygame.font.SysFont("Arial", 20)
    clock = pygame.time.Clock()

 
    username = input("Enter your username: ")
    user_id, sc, lvl = get_or_create_user(username)
    sp = 8 + (lvl - 1) * 2

    
    s = [(100, 100), (80, 100), (60, 100)]
    d = "RIGHT"
    f = (random.randrange(0, w, c), random.randrange(0, h, c))
    pause = False

  
    while f in s:
        f = (random.randrange(0, w, c), random.randrange(0, h, c))

    running = True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                save_score(user_id, sc, lvl)
                running = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_UP and d != "DOWN": d = "UP"
                elif e.key == pygame.K_DOWN and d != "UP": d = "DOWN"
                elif e.key == pygame.K_LEFT and d != "RIGHT": d = "LEFT"
                elif e.key == pygame.K_RIGHT and d != "LEFT": d = "RIGHT"
                elif e.key == pygame.K_p: pause = not pause  
                elif e.key == pygame.K_s: save_score(user_id, sc, lvl)  

        if pause:
            clock.tick(5)
            continue

        x, y = s[0]
        if d == "UP": y -= c
        elif d == "DOWN": y += c
        elif d == "LEFT": x -= c
        elif d == "RIGHT": x += c

        new = (x, y)
        if x < 0 or x >= w or y < 0 or y >= h or new in s:
            save_score(user_id, sc, lvl)
            print("Game Over!")
            running = False
            continue

        s.insert(0, new)

        if new == f:
            sc += 1
            if sc % 3 == 0:
                lvl += 1
                sp += 2
            while True:
                f = (random.randrange(0, w, c), random.randrange(0, h, c))
                if f not in s:
                    break
        else:
            s.pop()

        win.fill(black)
        for p in s: pygame.draw.rect(win, green, (p[0], p[1], c, c))
        pygame.draw.rect(win, red, (f[0], f[1], c, c))

        txt = "Score: " + str(sc) + "  Level: " + str(lvl)
        win.blit(font.render(txt, True, white), (10, 10))

        pygame.display.flip()
        clock.tick(sp)

    pygame.quit()


if __name__ == "__main__":
    create_tables()
    snake_game()


