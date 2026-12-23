# 微光 · 72 字节，找回暗场

[![一轮日食下，液晶画面、扩散层与背光阵列分离悬浮。打开微光交互示意](cover.jpg)](https://shangshang21.github.io/shangshang21/microglow/)

[打开交互示意](https://shangshang21.github.io/shangshang21/microglow/)　／　[下载离线网页](https://github.com/shangshang21/shangshang21/raw/refs/heads/gh-pages/microglow/index.html)　／　[实拍和原始项目](https://github.com/shangshang21/microglow-miniled)　／　[作品主页](../../)

这台便携屏花了我 400 元。亮块一出现，周围的黑底就发灰、泛紫。我先确认了电脑到驱动板的图像输入，再往下查驱动板到面板的背光控制。最终在这套硬件的启动流程中补上初始化，断电冷启动后仍然能看到分区效果。

## 先看一束光怎么走

在网页里选「白块」，把分层距离拉开，拖动最上层的白块。切换「全亮」和「分区」，观察下层的哪些灯会跟着移动。把层距收回，再看暗区的区别。也可以用方向键移动图案。

这是可交互的原理示意。图案、阵列密度、光晕和各层距离由绘图程序设定。它没有读取硬件，不代表该面板实际分区数、亮度、光学结构或实测曲线。网页中的切换只改变示意图。

## 实机上发生了什么

- 面板是 BOE NE160QDM-NM4 V8.5，驱动板是 JC2795L_R40.1。具体识别和信号路径见[硬件记录](https://github.com/shangshang21/microglow-miniled/blob/52b48c2d3afc999fed7087c20ce02af4c5fac299/README.md)。
- 新片段长 72 字节。第 35、62 字节与原位置的 FF 相同，片段内实际改变 70 个字节。调用入口另有 2 个差异，合计 72 个。封面底边的 72 道刻线对应片段，两个暗格标出未变的位置。[技术说明](https://github.com/shangshang21/microglow-miniled/blob/52b48c2d3afc999fed7087c20ce02af4c5fac299/docs/技术说明.md)记录了具体范围。
- 原机断电冷启动后，分区效果仍然可见。但电脑端开关的读回状态改变时，画面没有明显变化，因此公开版停用了分区切换。两张实拍的图案、构图和曝光不同，只用于展示现象。详见[验证记录](https://github.com/shangshang21/microglow-miniled/blob/52b48c2d3afc999fed7087c20ce02af4c5fac299/docs/验证记录.json)。

## 复现网页

在本目录下准备公开案例的指定版本，运行 Python 3 标准库构建脚本。

```sh
git clone https://github.com/shangshang21/microglow-miniled.git build/reference
git -C build/reference checkout --detach 52b48c2d3afc999fed7087c20ce02af4c5fac299
python3 build.py build/reference
```

打开 `build/index.html` 即可离线使用。[构建脚本](build.py)核对公开验证记录中的差异数量、配置区保留结果和两张照片的摘要，再把照片和[绘图程序](stack.js)嵌入[页面模板](viewer.html)。构建过程不需要固件、设备连接或访问密钥。

如需重新生成[封面](cover.html)，安装 Python Playwright 和 Chromium，在本目录执行 `python3 make_cover.py`。系统字体和浏览器版本会影响字形。

## 来源

尚尚提供硬件拆机、实机观察与两张照片。OpenAI Codex 协作制作交互示意、程序化日食图案与封面。照片只用于本案例展示，未纳入原仓库代码的 GPL 授权。详见[原项目文件与许可说明](https://github.com/shangshang21/microglow-miniled/blob/52b48c2d3afc999fed7087c20ce02af4c5fac299/NOTICE.md)。
