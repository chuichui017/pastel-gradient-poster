# 浅彩渐变海报 · pastel-gradient-poster

上传一张产品照，让 Agent 从商品和包装提取配色，重建浅彩渐变背景，安排标题、陈列和光影。只给一杯饮品也能开始。想做一组商品，可以把各款名称和价格一起发来，让说明紧跟对应的产品。

<p align="center">
  <a href="examples/cake-trio.jpg"><img src="examples/cake-trio.jpg" width="32%" alt="三点吃蛋糕，淡紫渐变背景上的三款小蛋糕"></a>
  <a href="examples/jackfruit-tea.jpg"><img src="examples/jackfruit-tea.jpg" width="32%" alt="红肉菠萝蜜，奶绿色茶饮与菠萝蜜、椰子"></a>
  <a href="examples/christmas-cakes.jpg"><img src="examples/christmas-cakes.jpg" width="32%" alt="雪夜有星光，雪地里的小屋和圣诞树蛋糕"></a>
</p>

**[下载 Skill 完整包](https://github.com/chuichui017/pastel-gradient-poster/releases/latest/download/pastel-gradient-poster.zip)　·　[查看发布记录](https://github.com/chuichui017/pastel-gradient-poster/releases)　·　[阅读设计规则](SKILL.md)**

点击图片查看「三点吃蛋糕」「红肉菠萝蜜」和「雪夜有星光」的生成效果。海报中的价格和活动信息仅作演示。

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

正式生图时，Agent 会把本次产品照和提示词提交给已配置的 Seedream 服务。日常生成无需连接个人图库，[随包参考图](references/index.md)仅在明确点名时供查阅。
