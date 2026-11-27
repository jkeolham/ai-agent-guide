#!/usr/bin/env python3
"""AI 에이전트 실전 가이드(ai-agent-guide) 패밀리 룩 PWA/파비콘 생성 스크립트.
디자인: 딥 네이비 배경 + 원형 림 + 말주머니/노트 배지 + 4각 AI 스파크 + 연결 노드.
2배 슈퍼샘플링(2048x2048) 렌더링 후 512/192/180/32 크기로 리사이즈.
"""
from pathlib import Path
from PIL import Image, ImageDraw

SIZE = 1024
OUT_DIR = Path(__file__).resolve().parent

BG_COLOR = (18, 25, 32)
RIM_FILL = (28, 38, 48)
RIM_BORDER = (52, 72, 88)
TEAL = (63, 168, 155)
TEAL_LIGHT = (111, 212, 198)
CORAL = (224, 98, 73)
GOLD = (245, 184, 65)
PAPER = (248, 245, 236)


def draw_spark(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color: tuple) -> None:
    """중앙이 오목한 4각 AI 스파크 아이콘을 그린다."""
    ir = int(r * 0.28)
    pts = [
        (cx, cy - r),
        (cx + ir, cy - ir),
        (cx + r, cy),
        (cx + ir, cy + ir),
        (cx, cy + r),
        (cx - ir, cy + ir),
        (cx - r, cy),
        (cx - ir, cy - ir),
    ]
    draw.polygon(pts, fill=color)


def build_icons() -> None:
    scale = 2
    w = h = SIZE * scale
    img = Image.new("RGBA", (w, h), BG_COLOR + (255,))
    draw = ImageDraw.Draw(img)

    cx, cy = w // 2, h // 2
    r_rim = int(w * 0.44)
    draw.ellipse(
        [cx - r_rim, cy - r_rim, cx + r_rim, cy + r_rim],
        fill=RIM_FILL + (255,),
        outline=RIM_BORDER + (255,),
        width=8 * scale,
    )

    # 말주머니 카드 (교육 + 용어 말주머니 상징)
    bx1, by1 = int(w * 0.23), int(h * 0.25)
    bx2, by2 = int(w * 0.77), int(h * 0.69)
    draw.rounded_rectangle(
        [bx1, by1, bx2, by2],
        radius=56 * scale,
        fill=PAPER + (255,),
        outline=TEAL + (255,),
        width=10 * scale,
    )
    # 말주머니 꼬리
    tail = [
        (int(w * 0.34), by2 - 4 * scale),
        (int(w * 0.27), int(h * 0.79)),
        (int(w * 0.44), by2 - 4 * scale),
    ]
    draw.polygon(tail, fill=PAPER + (255,))
    draw.line([tail[0], tail[1], tail[2]], fill=TEAL + (255,), width=10 * scale)

    # 말주머니 내부 AI 스파크 + 연결 노드
    draw_spark(draw, int(w * 0.42), int(h * 0.47), int(w * 0.12), CORAL + (255,))
    draw_spark(draw, int(w * 0.63), int(h * 0.38), int(w * 0.055), GOLD + (255,))

    # 우하단 연결 선과 텍스트 라인 느낌의 바
    bar_x1, bar_x2 = int(w * 0.54), int(w * 0.70)
    draw.rounded_rectangle(
        [bar_x1, int(h * 0.48), bar_x2, int(h * 0.515)],
        radius=12 * scale,
        fill=TEAL + (255,),
    )
    draw.rounded_rectangle(
        [bar_x1, int(h * 0.545), int(w * 0.66), int(h * 0.58)],
        radius=12 * scale,
        fill=TEAL_LIGHT + (255,),
    )

    master = img.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    targets = {
        "icon-512.png": 512,
        "icon-192.png": 192,
        "favicon-180.png": 180,
        "favicon-32.png": 32,
    }
    for fname, px in targets.items():
        out = master.resize((px, px), Image.Resampling.LANCZOS)
        out.save(OUT_DIR / fname, format="PNG")
        print(f"Generated {fname} ({px}x{px})")


if __name__ == "__main__":
    build_icons()
