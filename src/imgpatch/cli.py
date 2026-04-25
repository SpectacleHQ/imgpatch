"""CLI entry point — compose images via command line."""

from __future__ import annotations

import argparse

from imgpatch.core import load_image, save_image, compose


def run() -> None:
    parser = argparse.ArgumentParser(
        description="将图片1指定矩形区域覆盖到图片2相同位置"
    )
    parser.add_argument("image1", help="源图片路径（提供矩形区域）")
    parser.add_argument("image2", help="目标图片路径（被覆盖）")
    parser.add_argument("x1", type=int, help="矩形左上角 x")
    parser.add_argument("y1", type=int, help="矩形左上角 y")
    parser.add_argument("x2", type=int, help="矩形右下角 x")
    parser.add_argument("y2", type=int, help="矩形右下角 y")
    parser.add_argument(
        "-o", "--output", default="output.png", help="输出路径，默认 output.png"
    )
    args = parser.parse_args()

    img1 = load_image(args.image1)
    if img1 is None:
        print(f"错误：无法读取 {args.image1}")
        return

    img2 = load_image(args.image2)
    if img2 is None:
        print(f"错误：无法读取 {args.image2}")
        return

    try:
        result = compose(img1, img2, args.x1, args.y1, args.x2, args.y2)
    except ValueError as e:
        print(f"错误：{e}")
        return

    save_image(result, args.output)
    print(f"已保存到 {args.output}")
