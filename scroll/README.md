# 往下掉的长卷

[← 回到主页](https://github.com/shangshang21)

主页上那一卷会动的图。「尚尚」第二个字右上角的一点松了，掉下来变成一颗星，一格一格往下掉，每一格换一个领域、一种画法。

手机上看竖版，电脑上看横版。两版各自构图，不是同一张拉宽的。

| 格 | 竖版 | 横版 | 怎么画的 |
|---|---|---|---|
| 开场 | [00-name](00-name.svg) | [00-name-w](00-name-w.svg) | 从字体里拆出「尚」的那一点，掉落走的是抛物线 |
| 九个宇宙 | [01-films](01-films.svg) | [01-films-w](01-films-w.svg) | 九帧画面叠在一起，移动的只有每一条的位置；星星在每一条里都有自己的画法，所以掉过边界时会一半一半 |
| 五种天气 | [02-pages](02-pages.svg) | [02-pages-w](02-pages-w.svg) | 雨字头不动，只换下半个字，笔画从最细描到最粗 |
| 小村 | [04-village](04-village.svg) | [04-village-w](04-village-w.svg) | [拼布月夜](https://github.com/shangshang21/moon-diorama)在同一个机位渲染两张，一张没亮灯，一张亮着，中间用一圈软边的光推开 |
| 尾流 | [03-wake](03-wake.svg) | [03-wake-w](03-wake-w.svg) | 见下 |

## 尾流的墨线

1. 用 [wake_uv.cpp](src/wake_uv.cpp) 算出雷诺数 100 的圆柱绕流，存下整块速度场。它由[原来的求解器](../notes/wake/wake.cpp)改来，算法没动，只改了输出。
2. 流场的一个周期约 5.69 个时间单位，正好接近 91 帧，所以可以首尾相接。
3. [streak.py](src/streak.py) 在上游排一列小孔，不停放墨，让每一粒墨跟着流场走。同一个孔放出的墨连起来，就是一根线。
4. 墨线会被漩涡越拉越长。拉得太散的地方直接断开，再精简掉多余的点。
5. 48 帧矢量线条轮流显示，没有用一张位图。

第一版想让线条在两帧之间自动过渡，结果漩涡里的线全缠在一起：那里相邻两粒墨很快就各走各的，没法插值。最后改成一帧一帧地翻。

## 太阳那一格

`06-dot.webp` 和 `06-dot-w.webp` 录自[那一点是太阳](https://github.com/shangshang21/that-dot)的真实画面，按时间一帧一帧截下来，没有补画。竖版给手机，横版给电脑。

## 黑洞那一格

`07-hole.webp` 和 `07-hole-w.webp` 录自[翻不回来](https://github.com/shangshang21/no-way-back)的真实画面。过线以后真实要走 28.4 秒，录的时候压到了 4 秒多。

## 报馆那一格

`09-press.webp` 和 `09-press-w.webp` 剪自[报馆](https://github.com/shangshang21/one-street)的真实画面，挑了六段接在一起，最后灭灯那段放快了 1.8 倍。

## 自己画一遍

```sh
cd scroll/src
python -m pip install fonttools brotli pillow numpy scipy
mkdir -p build ../out ../img
c++ -O3 -std=c++17 wake_uv.cpp -o build/wake
build/wake 100 24 build/b 42240
python streak.py
python p3.py && python w3.py
```

其他几格要先备好字体，放进 `fonts` 文件夹：思源宋体、思源黑体、Archivo、霞鹜文楷、马善政、站酷快乐体、站酷庆科黄油体、缝合像素、滑油字、得意黑等，都是 OFL 授权，文件名见 [lib.py](src/lib.py)。九个宇宙那一格还要从[另一个你](https://github.com/shangshang21/another-you)里各渲染一帧，存成 `img/raw_*.png`。

README 里的图不能跑脚本，所以动画全部是 CSS。系统里开了「减少动态效果」，画面会停住。
