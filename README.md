# 浅彩渐变海报 · pastel-gradient-poster

上传一张产品照，让 Agent 从商品和包装提取配色，重建浅彩渐变背景，安排标题、陈列和光影。只给一杯饮品也能开始。想做一组商品，可以把各款名称和价格一起发来，让说明紧跟对应的产品。

**[下载 Skill 完整包](https://github.com/chuichui017/pastel-gradient-poster/releases/latest/download/pastel-gradient-poster.zip)**　·　[查看发布记录](https://github.com/chuichui017/pastel-gradient-poster/releases)　·　[阅读设计规则](SKILL.md)

<p align="center">
  <a href="references/pastel-dessert/fruit-trio.webp"><img src="references/pastel-dessert/fruit-trio.webp" width="23%" alt="浅黄渐变上的三款水果甜点"></a>
  <a href="references/pastel-dessert/blue-collection.webp"><img src="references/pastel-dessert/blue-collection.webp" width="23%" alt="蓝色渐变上的系列陈列"></a>
  <a href="references/velvet-stage/duo-menu.jpg"><img src="references/velvet-stage/duo-menu.jpg" width="23%" alt="红丝绒背景的双杯酒单"></a>
  <a href="references/dark-spotlight/glass-rims.jpg"><img src="references/dark-spotlight/glass-rims.jpg" width="23%" alt="暗场侧光下的双杯海报"></a>
</p>

左侧两张是浅彩渐变构图参考，右侧两张是指定深色场景的项目示例。图中的价格和时段仅作演示。[查看随包参考图及用途](references/index.md)

## 安装与使用

1. 下载上方的 ZIP，解压后把整个 `pastel-gradient-poster` 文件夹放入 Agent 的技能目录。例如在 Codex 中，入口文件可以放在 `~/.codex/skills/pastel-gradient-poster/SKILL.md`。保留同级子目录。
2. 要生成图片，需在使用的 Agent 中自行配置并授权 **Seedream 5.5 MCP**，让它能调用 `seedream_generate` 和 `seedream_get_job`。[查看接入说明和请求示例](agents/seedream.md)
3. 在新会话里选中 `$pastel-gradient-poster`，上传商品照。也可以直接描述主题，或附上必须保留的文案。

## 试试这些说法

| 想做什么 | 附图后可以这样说 |
|---|---|
| 让 Agent 自己选 | `$pastel-gradient-poster` |
| 按产品选色 | 这杯凤梨茶做一张夏日海报。保留杯标，标题叫「凤梨有风」。 |
| 给多款商品排字 | 两款分别是青提冰茶 ¥18、柠香红茶 ¥16。品名和价格放在各自杯子旁边。 |
| 指定背景 | 背景从深松绿渐变到墨蓝，用侧光照亮玻璃杯边。 |
| 只改一处 | 保留这一版的构图和配色，把副标题换成「周末见」。 |

默认使用商品本身的颜色设计浅彩渐变。随拍里的手、桌面和室内环境会被排除，需要保留时可以点名。品牌、价格、活动日期等信息以你提供的内容为准。明确要求模拟时才拟示例。

## 设计与检查

- [背景与取色](styles/pastel-dessert/style.md) · [自动排版](compositions/auto-layout.md) · [字体搭配](typography/pairing.md) · [网格与间距](typography/grid.md)
- [主体与标题占比](compositions/scale.md) · [25 个测试情境](evals/cases.md)

V1.8 在布局和出图后分别检查商品、承托、道具与标题的边界。可用 Python 3 运行[随包脚本](scripts/check_scale.py)，也可以按表计算。脚本只计算输入的坐标，占比检查需要 Agent 先观察画面并给出边界。

正式生图时，Agent 会把本次产品照和提示词提交给已配置的 Seedream 服务。日常生成无需连接个人图库，随包参考图仅在明确点名时供查阅。
