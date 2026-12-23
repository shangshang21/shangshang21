<img src="media/ink.jpg" width="100%" alt="SHANGSHANG · 独立开发者，山水与三维网格">

我是尚尚，独立开发者。我和 AI 一起写模拟器、做硬件、搭三维场景，也做短片。这里挑了几件作品，把过程、数据和能动手试的部分一起留下。

[流体模拟](https://shangshang21.github.io/shangshang21/)　／　[多智能体](https://github.com/shangshang21/shangshang21/tree/main/notes/arena)　／　[硬件与固件](https://github.com/shangshang21/microglow-miniled)　／　[数据系统](https://github.com/shangshang21/shangshang21/blob/main/notes/echo.md)　／　[三维制作](https://github.com/shangshang21/shangshang21/blob/main/notes/moon.md)　／　[影像](https://github.com/shangshang21/ai-video-ad-case-study)

## 01　涡街 · 风吹过圆柱，为什么会有节拍？

[![圆柱尾流的涡旋交替脱落，下方曲线同步显示探针处的横向流速。点击进入交互观察台](notes/wake/images/wake.gif)](https://shangshang21.github.io/shangshang21/)

来流始终匀速。只改变流体的黏度，同样的一次微小扰动，在一组里逐渐消退，在另一组里却长成了有节奏的涡街。用 C++ 算出流场，再用 Python 从探针记录中量出周期。

[进入交互观察台](https://shangshang21.github.io/shangshang21/)　·　[四组实验与误差分析](https://github.com/shangshang21/shangshang21/tree/main/notes/wake)　·　[求解器源码](https://github.com/shangshang21/shangshang21/blob/main/notes/wake/wake.cpp)

## 02　双机擂台 · 如果提前一回合开火呢？

两个 AI 通过各自的 MCP 接口，在同一张地图上行动。双方先锁定动作，裁判收到两份指令后，先处理移动，再同时结算射击。谁的网络更快，都拿不到先手。

下面是一次 20 回合实战的最后两步。固定其余动作，把 B 第 19 回合的等待改成向右射击，结局就从 **A 获胜变成了平局**。

[![第 19 回合的局部地图，B 等待或向右射击的两种结局](media/turn19.svg)](https://github.com/shangshang21/shangshang21/tree/main/notes/arena)

[实验设计与结论](https://github.com/shangshang21/shangshang21/tree/main/notes/arena)　·　[20 回合数据](https://github.com/shangshang21/shangshang21/blob/main/notes/arena/rounds.csv)　·　[Python 复演脚本](https://github.com/shangshang21/shangshang21/blob/main/notes/arena/replay.py)

## 03　微光 · 让一块 Mini LED 屏重新显示黑夜

一台 400 元的便携屏，明明能做分区背光，显示黑色时却泛紫。我拆机核对面板和驱动板，沿着信号链找到了缺失的初始化步骤，给这块板的固件补上了 **72 字节**的初始化代码。

断电冷启动后，分区背光依然有效。Windows 控制面板能读到开关状态变化，但肉眼看不到对应变化，所以公开版停用了这个开关。

[实拍与排查记录](https://github.com/shangshang21/microglow-miniled)　·　[固件技术说明](https://github.com/shangshang21/microglow-miniled/blob/main/docs/技术说明.md)　·　[Windows 控制面板](https://github.com/shangshang21/microglow-miniled/tree/main/apps)

## 04　工具与数据 · 一次操作应该算几次？

**[Echo · 学习调度与数据一致性](https://github.com/shangshang21/shangshang21/blob/main/notes/echo.md)**　网络中断后，同一条评分可能被提交两次。服务端先按事件编号去重，再推进复习计划。展示、重试和统计都围绕真实保存的记录来设计。

**[Hotdesk · 本地内容工作台](https://github.com/shangshang21/hotdesk)**　把素材整理、语音分离、转写、配音和混音串成制作流程。操作者可以在双语对照表里改一句台词，也可以让 AI 通过 [MCP 接口](https://github.com/shangshang21/hotdesk/blob/main/src/mcp.mjs) 调用工具。

## 05　三维与影像 · 从针脚到镜头

[![拼布月夜中同一栋房子在两轮制作中的同机位对照](media/iterations.jpg)](https://github.com/shangshang21/shangshang21/blob/main/notes/moon.md)

**[拼布月夜](https://github.com/shangshang21/shangshang21/blob/main/notes/moon.md)**　左列是程序搭的屋子，右列是换用 Blender 建模、烘焙灯光后的同机位画面。墙上每块毛毡石边缘都有立体针脚，最终场景用 Three.js 实时渲染。

**[NOCTELLE · Wear the Night](https://github.com/shangshang21/ai-video-ad-case-study)**　虚构品牌的 36 秒广告，13 个镜头，6 版剪辑。我负责定方向、选镜头与验收。Claude 参与分镜和制作，Codex 做了[另两版剪辑](https://github.com/shangshang21/ai-video-ad-case-study/tree/main/codex)。同一批素材，换个切点，节奏就变了。

---

**可直接体验**　[动效图鉴 · 43 个实验](https://shangshang21.github.io/motion-field-guide/)　／　[Black Box · 互动推理](https://shangshang21.github.io/black-box/v2/)　／　[把夜晚留一盏灯 · 代码动画](https://shangshang21.github.io/leave-a-light-on/)　／　[风也温柔 · 短片集](https://shangshang21.github.io/feng-ye-wen-rou/)
