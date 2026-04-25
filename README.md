# imgpatch

图片局部裁剪覆盖工具 — 从源图片选取矩形区域，覆盖到目标图片的相同位置。

## 安装

```bash
uv sync
```

## 使用

```bash
uv run imgpatch <源图片> <目标图片> <x1> <y1> <x2> <y2> [-o 输出路径]
```

参数：
- `源图片` — 提供矩形区域的图片
- `目标图片` — 被覆盖的图片
- `x1, y1` — 矩形左上角坐标
- `x2, y2` — 矩形右下角坐标
- `-o, --output` — 输出路径，默认 `output.png`

示例：

```bash
uv run imgpatch source.png target.png 100 100 300 300 -o result.png
```

## 技术栈

- Python 3.14
- OpenCV (headless)
- uv
