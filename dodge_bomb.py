
import os
import random
import sys
import time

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


# 追加機能1：ゲームオーバー画面
def gameover(screen: pg.Surface) -> None:
    """
    ゲームオーバー画面を5秒間表示する関数
    引数：ゲーム画面のSurface
    戻り値：なし
    """
    # 黒色の半透明Surfaceを生成
    gameover_img = pg.Surface((WIDTH, HEIGHT))
    gameover_img.fill((0, 0, 0))
    gameover_img.set_alpha(200)

    # Game Overの文字を生成
    font = pg.font.Font(None, 100)
    txt = font.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    # 泣いているこうかとんの画像を生成
    kk_img = pg.image.load("fig/8.png")

    # 画面への描画
    gameover_img.blit(txt, txt_rct)
    gameover_img.blit(kk_img, (WIDTH // 2 - 300, HEIGHT // 2 - 50))
    gameover_img.blit(kk_img, (WIDTH // 2 + 200, HEIGHT // 2 - 50))
    screen.blit(gameover_img, (0, 0))

    pg.display.update()
    time.sleep(5)


# 追加機能2：爆弾の拡大・加速
def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    10段階の爆弾画像と速度倍率を生成する関数
    引数：なし
    戻り値：爆弾Surfaceのリスト、速度倍率のリスト
    """
    bb_imgs = []

    for r in range(1, 11):
        bb_img = pg.Surface((20 * r, 20 * r))
        pg.draw.circle(bb_img, (255, 0, 0), (10 * r, 10 * r), 10 * r)
        bb_img.set_colorkey((0, 0, 0))
        bb_imgs.append(bb_img)

    bb_accs = [a for a in range(1, 11)]

    return bb_imgs, bb_accs


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

    # 追加機能2：爆弾画像と速度倍率の初期化
    bb_imgs, bb_accs = init_bb_imgs()
    bb_img = bb_imgs[0]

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

        # 追加機能2：時間経過による拡大・加速
        level = min(tmr // 500, 9)

        bb_img = bb_imgs[level]
        bb_rct = bb_img.get_rect(center=bb_rct.center)

        avx = vx * bb_accs[level]
        avy = vy * bb_accs[level]

        bb_rct.move_ip(avx, avy)

        # 練習3：爆弾の反射
        yoko, tate = check_bound(bb_rct)

        if not yoko:
            vx = -vx

        if not tate:
            vy = -vy

        bb_rct.clamp_ip(screen.get_rect())
        screen.blit(bb_img, bb_rct)

        # 練習4：衝突判定
        if kk_rct.colliderect(bb_rct):
            gameover(screen)
            return

        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
