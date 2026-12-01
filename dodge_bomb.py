
import os
import random
import sys

import pygame as pg


WIDTH, HEIGHT = 1100, 650

# 練習1：押下キーと移動量の対応辞書
DELTA = {
    pg.K_UP: (0, -5),
    pg.K_DOWN: (0, 5),
    pg.K_LEFT: (-5, 0),
    pg.K_RIGHT: (5, 0),
}

os.chdir(os.path.dirname(os.path.abspath(__file__)))


# 練習3：画面内判定関数
def check_bound(obj_rct: pg.Rect) -> tuple[bool, bool]:
    """
    オブジェクトが画面内にあるか判定する関数
    引数：こうかとんRectまたは爆弾Rect
    戻り値：横方向と縦方向の判定結果
    画面内ならTrue、画面外ならFalse
    """
    yoko, tate = True, True

    if obj_rct.left < 0 or WIDTH < obj_rct.right:
        yoko = False

    if obj_rct.top < 0 or HEIGHT < obj_rct.bottom:
        tate = False

    return yoko, tate


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

    # 練習2：爆弾の生成
    bb_img = pg.Surface((20, 20))
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)
    bb_img.set_colorkey((0, 0, 0))

    bb_rct = bb_img.get_rect()
    bb_rct.center = (
        random.randint(10, WIDTH - 10),
        random.randint(10, HEIGHT - 10),
    )

    vx, vy = 5, 5

    clock = pg.time.Clock()
    tmr = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        screen.blit(bg_img, [0, 0])

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]

        # 練習1：辞書を用いた移動量の計算
        for key, delta in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += delta[0]
                sum_mv[1] += delta[1]

        kk_rct.move_ip(sum_mv)

        # 練習3：こうかとんの画面外判定
        if not all(check_bound(kk_rct)):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])

        screen.blit(kk_img, kk_rct)

        # 練習2：爆弾の移動
        bb_rct.move_ip(vx, vy)

        # 練習3：爆弾の反射
        yoko, tate = check_bound(bb_rct)

        if not yoko:
            vx = -vx

        if not tate:
            vy = -vy

        bb_rct.clamp_ip(screen.get_rect())
        screen.blit(bb_img, bb_rct)

        # 練習4：こうかとんと爆弾の衝突判定
        if kk_rct.colliderect(bb_rct):
            return

        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
