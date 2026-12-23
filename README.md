<img src="media/ink.jpg" width="100%" alt="SHANGSHANG · 独立开发者，山水与三维网格">

我是尚尚，独立开发者。我和 AI 一起做实验，从一块屏幕的背光固件，到两个智能体的对局，再到风吹过圆柱时留下的涡旋。

[流体模拟](https://shangshang21.github.io/shangshang21/)　／　[多智能体](https://shangshang21.github.io/shangshang21/arena/)　／　[硬件与固件](https://shangshang21.github.io/shangshang21/microglow/)　／　[数据系统](https://github.com/shangshang21/shangshang21/blob/main/notes/echo.md)　／　[三维制作](https://github.com/shangshang21/shangshang21/blob/main/notes/moon.md)　／　[影像](https://github.com/shangshang21/ai-video-ad-case-study)

[![01 涡街 · 用朱红与青碧色的刻线呈现圆柱尾流。点击进入交互观察台](notes/wake/images/cover.jpg)](https://shangshang21.github.io/shangshang21/)

### 风速恒定，为什么尾流会有节拍？

我用 C++ 模拟了风吹过圆柱的过程。只改变黏度，轻推一下尾流，一组慢慢恢复平静，另一组却开始有节奏地左右摆动。青红色的刻线取自同一帧模拟。点开封面，在「对照」里拖动分界线，看两种尾流如何分岔。

[进入交互观察台](https://shangshang21.github.io/shangshang21/)　·　[四组实验与误差分析](https://github.com/shangshang21/shangshang21/tree/main/notes/wake)　·　[求解器源码](https://github.com/shangshang21/shangshang21/blob/main/notes/wake/wake.cpp)

[![02 双机擂台 · 第 19 回合，青色 A 与红色 B 对峙，点开漫画封面进入复盘](notes/arena/cover.png)](https://shangshang21.github.io/shangshang21/arena/)

### 只改一条指令，能救下 B 吗？

两个 AI 通过各自的 MCP 接口在同一张地图上对战。第 19 回合开始前，B 只剩 1 点生命，A 正要走进它的射程。你可以替 B 改写这一步。其余指令全部锁定，由同一套 Python 裁判规则重算最后两回合。

[进入双机擂台](https://shangshang21.github.io/shangshang21/arena/)　·　[裁判规则与九种推演](https://github.com/shangshang21/shangshang21/tree/main/notes/arena)　·　[20 回合数据](https://github.com/shangshang21/shangshang21/blob/main/notes/arena/rounds.csv)　·　[复演脚本](https://github.com/shangshang21/shangshang21/blob/main/notes/arena/replay.py)

[![03 微光 · 拆开 Mini LED 看日食。拖动亮区，观察背光阵列如何响应](notes/microglow/cover.jpg)](https://shangshang21.github.io/shangshang21/microglow/)

### 一块 400 元的屏幕，为什么亮得起来却暗不下去？

黑底总泛紫。我沿着驱动板查到面板的背光接口，给启动流程补上了 72 字节的初始化代码。断电重启后，亮块周围的黑底终于暗了下来。电脑端的分区开关仍然没有可见效果，我在公开版里停用了它。

[拆开背光看原理](https://shangshang21.github.io/shangshang21/microglow/)　·　[实拍与排查记录](https://github.com/shangshang21/microglow-miniled)　·　[固件技术说明](https://github.com/shangshang21/microglow-miniled/blob/main/docs/技术说明.md)　·　[Windows 控制面板](https://github.com/shangshang21/microglow-miniled/tree/main/apps)

## 04　工具与数据 · 一次操作应该算几次？

**[Echo · 学习调度与数据一致性](https://github.com/shangshang21/shangshang21/blob/main/notes/echo.md)**　网络中断后，同一条评分可能被提交两次。服务端先按事件编号去重，再推进复习计划。展示、重试和统计都围绕真实保存的记录来设计。

**[Hotdesk · 本地内容工作台](https://github.com/shangshang21/hotdesk)**　把素材整理、语音分离、转写、配音和混音串成制作流程。操作者可以在双语对照表里改一句台词，也可以让 AI 通过 [MCP 接口](https://github.com/shangshang21/hotdesk/blob/main/src/mcp.mjs) 调用工具。

## 05　三维与影像 · 从针脚到镜头

[![拼布月夜中同一栋房子在两轮制作中的同机位对照](media/iterations.jpg)](https://github.com/shangshang21/shangshang21/blob/main/notes/moon.md)

**[拼布月夜](https://github.com/shangshang21/shangshang21/blob/main/notes/moon.md)**　左列是程序搭的屋子，右列是换用 Blender 建模、烘焙灯光后的同机位画面。墙上每块毛毡石边缘都有立体针脚，最终场景用 Three.js 实时渲染。

**[NOCTELLE · Wear the Night](https://github.com/shangshang21/ai-video-ad-case-study)**　虚构品牌的 36 秒广告，13 个镜头，6 版剪辑。我负责定方向、选镜头与验收。Claude 参与分镜和制作，Codex 做了[另两版剪辑](https://github.com/shangshang21/ai-video-ad-case-study/tree/main/codex)。同一批素材，换个切点，节奏就变了。

---

**可直接体验**　[动效图鉴 · 43 个实验](https://shangshang21.github.io/motion-field-guide/)　／　[Black Box · 互动推理](https://shangshang21.github.io/black-box/v2/)　／　[把夜晚留一盏灯 · 代码动画](https://shangshang21.github.io/leave-a-light-on/)　／　[风也温柔 · 短片集](https://shangshang21.github.io/feng-ye-wen-rou/)
