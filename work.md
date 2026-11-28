# 夜宴谜局技术文档

文件：`work.md`。版本日期：2026-11-29。适用于目录 `D:\chatgpt\hxz` 当前工作区中的本轮改版。

本文面向接手开发者，说明用户要求、现有实现、修改入口、验证与发布方法。体验步骤和逐项验收见 `工作流.md`。下文的“已实现”指代码已落地，不表示已完成桌面图形或浏览器实机验收。

## 1 技术基线

| 项目 | 当前方案 |
|---|---|
| 引擎 | 仓库配套 Ren’Py 8.3.3 |
| 脚本 | `.rpy` 剧情与 screen language，嵌入 Python 状态逻辑 |
| 设计坐标 | 1280 × 720，按引擎显示区域缩放 |
| 视频 | 已有 VP9 WebM，由 Ren’Py Movie 显示 |
| 人物 | 已有透明 PNG 立绘，ATL 缩放与位移动画 |
| 对白来源 | `前三幕对话(1).docx`，不覆盖原稿 |
| 音频 | `audio/banquet_amb.ogg` 低音量循环 |
| 中文 | `config.language = "schinese"`，文楷字体与已有翻译 |
| 发布 | GitHub Actions 构建 Ren’Py Web，部署 GitHub Pages |
| 后端 | 本轮没有新增独立服务端、数据库或接口 |

仓库地址：https://github.com/kakssjs/hxz。

配置的网页目标地址：https://kakssjs.github.io/hxz/。本轮没有验证该地址已部署当前修改。

## 2 需求约束

1. 加载与启动阶段使用古画，不能继续使用古画和新画混合的主视觉。
2. 主菜单使用新画；保持现有标题、立轴与菜单组织。
3. 开始夜宴后保留原入画视频、跳过行为与开场旁白。
4. 宴会探索使用视频，不能被全屏静态图覆盖。
5. 移除黄色光点，保留人物与物件的实际可操作性。
6. 人物交流不切换到独立背景，不用黑场接全屏人物片段。
7. 人物从对应位置向前呈现并介绍，再接原有交谈。
8. 不因动画时长改变耗刻、证据或结局判定。

“点击不跳转”在此约束的是玩家看到的场景和机位。内部仍使用 Ren’Py label 与 Jump 调度剧情；这不是网页导航，也不会打开另一页面。

## 3 文件结构与职责

| 路径 | 职责 |
|---|---|
| `夜宴谜局/game/script.rpy` | splashscreen、start、入画与开场旁白 |
| `夜宴谜局/game/screens.rpy` | 主菜单、对话、选项、存读档和设置界面 |
| `夜宴谜局/game/videos.rpy` | Movie 定义及保留的旧短片播放工具 |
| `夜宴谜局/game/characters.rpy` | 角色、立绘与各幕背景别名 |
| `夜宴谜局/game/act_scenes.rpy` | 各幕探索 screen、透明热区、更漏与提示 |
| `夜宴谜局/game/guest_staging.rpy` | 原位向前动画、人物身份表、首次介绍 |
| `夜宴谜局/game/act1.rpy` 至 `act5.rpy` | 各幕入口、分支、推进、露相及结局 |
| `夜宴谜局/game/variables.rpy` | 状态初始化、耗刻、线索与 flag 工具 |
| `夜宴谜局/game/gallery.rpy` | 线索图鉴、解锁弹卡及收集界面 |
| `夜宴谜局/game/options.rpy` | 名称、版本、语言、存档和构建选项 |
| `make_presplash.py` | 生成网页加载主视觉 |
| `.github/web_index_patch.py` | 修补 SDK 网页模板主题并复制加载图 |
| `.github/workflows/pages.yml` | 检查、网页构建、上传与部署 |

修改原则：剧情条件在各幕脚本维护；坐标和提示在场景 screen 维护；人物动作在 guest_staging 维护。不要用修改对白的方式解决画面问题。

## 4 画面状态与控制流

| 状态 | 入口 | 背景 | 退出条件 |
|---|---|---|---|
| 网页加载 | Ren’Py Web 模板 | `web-presplash.jpg` 古画主视觉 | 引擎与资源加载完成 |
| 启动古画 | `splashscreen` | `gui/ancient_painting.jpg` | 短暂停留结束 |
| 主菜单 | `main_menu` screen | `gui/main_menu_still.jpg` 新画 | 点击开始或其他菜单项 |
| 入画演出 | `start` | `entry_movie` | 等待结束或点击跳过 |
| 开场旁白 | `start` 后半段 | `banquet_movie` | 完成旁白 |
| 宴会探索 | `actN_hub` 调用 `actN_scene` | 宴会视频与幕色调 | 点击人物、物件或推进 |
| 人物交谈 | `actN_人物` | 原宴会视频与前景立绘 | 分支结束后返回 hub |
| 风险与结局 | 原露相、府门和结局标签 | 原剧情指定背景 | 原有条件 |

### 4.1 古画与新画素材

- 启动古画：`game/gui/ancient_painting.jpg`，本轮取已有 `18.mp4` 的首帧副本。
- 网页古画：`夜宴谜局/web-presplash.jpg`，保留现有标题和装饰，但背景改为纯古画。
- 菜单新画：`game/gui/main_menu_still.jpg`。
- `make_presplash.py` 当前仍依赖 `_work_tmp/f18_000.png` 与 `_work_tmp/f1409_000.png`，且使用本机绝对路径。现有生成结果可直接参与构建，但从全新克隆重新生成时必须先准备来源帧；后续应迁移到受版本控制的素材路径并参数化根目录。

### 4.2 视频底层

`videos.rpy` 定义 `banquet_movie`：

```renpy
image banquet_movie = Movie(
    play="videos/menu_bg.webm", loop=True, size=(1280, 720),
    start_image="images/backgrounds/crowd.jpg",
    image="images/backgrounds/crowd.jpg")
```

`characters.rpy` 的 `bg act1` 至 `bg act4` 均引用该显示对象。第五幕开场使用 `bg act4`，府门仍使用原 `bg exposed`。

各探索 screen 不再叠加 `crowd.jpg`，避免把视频遮住。屏幕上仍可叠加半透明幕色调及 HUD。视频是展示层，剧情时间仍由 `spend_time()` 控制。

当前多处 `scene` 和跨幕调用可能重新启动 Movie；“循环视频背景”不承诺跨所有剧情切换保持同一播放时间。若要求精确续播，应专门验证并重构背景生命周期。

## 5 人物交互实现

### 5.1 热区

通用 `dot(x, y, tip, jump_to, size=1.0)` screen 的名字保留，以减少调用变更；它已经不画圆点，内部使用透明 button。

| 项目 | 当前值 |
|---|---|
| 人物热区 | 88 × 120 设计像素 |
| 其他热区 | 48 × 44 设计像素 |
| 定位 | `xpos/ypos` 为归一化位置，中心锚点 |
| 点击 | `Jump(jump_to)` |
| 提示 | tooltip，探索 screen 每次求值 `GetTooltip()` |
| 可见背景 | 无，悬停也不显示黄色标记 |

人物尺寸目前通过 tip 是否含“交谈”或“询问”推断。`size` 仅为兼容旧调用保留，当前未参与尺寸计算。后续扩展应改用显式 target 类型与宽高，避免文案改变误伤热区。

阿簪领花等未包含上述关键词的目标仍使用小热区，需要在实机验收中单独确认可发现性。鼠标悬停提示不能替代触屏交互设计。

### 5.2 原位向前参数

`guest_forward(sx, sy)` 使用底部中心锚点：

- 起点：`(sx, sy)`，缩放 0.42，透明度 0。
- 0.18 秒内淡入。
- 0.65 秒内放大到 0.92。
- 终点：`x = sx * 0.65 + 0.175`，`y = 0.94`。
- 剧情等待 0.65 秒后调用身份介绍。

| tag | 人物 | 起点 x | 起点 y |
|---|---|---:|---:|
| han | 韩熙载 | 0.265 | 0.700 |
| lang | 郎粲 | 0.605 | 0.590 |
| zhu | 朱铣 | 0.665 | 0.760 |
| chen | 陈致雍 | 0.555 | 0.470 |
| lijiaming | 李家明 | 0.462 | 0.480 |
| liji | 李姬 | 0.115 | 0.750 |
| wangwushan | 王屋山 | 0.700 | 0.800 |
| shuya | 舒雅 | 0.345 | 0.470 |
| deming | 德明 | 0.555 | 0.470 |

这些是当前代码参数，不是已通过实机对齐的最终美术坐标。热区中心和立绘底部起点用途不同，不应机械设成同一个 y 值。

### 5.3 各幕入口示例

```renpy
label act1_langcan:
    show lang at guest_forward(0.605, 0.59)
    pause 0.65
    call introduce_guest("lang")
    menu:
        "如何与郎粲交谈？"
        # 接原有分支
```

分支结束继续执行原 `hide lang` 和 `jump act1_hub`。特殊提前退出、露相和跨幕路径也必须清理人物；验收不能只覆盖正常结束。

### 5.4 首次介绍

`guest_profiles` 保存人物名和短身份描述。`introduce_guest(tag)` 检查 `flag("introduced_" + tag)`，首次设置该 flag 并由 `narrator_c` 显示描述。

介绍不调用 `spend_time()`，同局跨幕不重复；开新局 `reset_all_state()` 清空 flags 后重新介绍。新增人物必须同时补齐图片、角色定义、热区、交谈标签和 guest_profiles，避免字典查找失败。

### 5.5 当前表现限制

原背景视频内仍有人物，前景立绘是独立叠加，可能出现同一人物留在背景又出现在前景的重复形象。当前不具备人物抠像视频、空场底片、背景修补或真实行走动作。

如果最终验收要求“原座位人物真正离开并走到前景”，下一步需要：固定机位空场背景、独立透明人物序列或视频、人物遮挡关系、对应离席状态素材。获得这些素材后才能实现真实的空间移动；仅调整 zoom 无法解决背景中的重复人影。

## 6 状态与剧情规则

| 状态或函数 | 用途 | 本轮处理 |
|---|---|---|
| `ke_left` | 更漏剩余刻数 | 沿用原规则 |
| `spend_time(n)` | 扣刻，下限为 0 | 动画与介绍不调用 |
| `elapsed()` | 返回 `12 - ke_left` | 保留时机判定 |
| `clues` / `clue_order` | 已获线索与显示顺序 | 保留 |
| `flags` / `flag()` / `set_flag()` | 本局剧情标记 | 新增 introduced 前缀 |
| `has_flower` / `gave_flower_set` | 花与赠花状态 | 保留 |
| `exposed_this_act` / `exposed_reason` | 本幕露相状态 | 保留 |
| `busted_count` | 累计露相 | 保留结局条件 |
| `chuangta_click_count` | 内寝反复观察 | 保留 |
| `pinghou_visits` | 屏后进入次数 | 保留 |
| `persistent.endings_seen` | 跨局结局收集 | 保留 |

`reset_all_state()` 在第一幕入口重置本局状态。旧注释将跨幕线索称为 persistent，但这些本局字段实际上不是 Ren’Py persistent 存储；只有明确写到 `persistent` 对象的内容才是跨局收集数据。

第五幕代码以密笺 `miji_dizheng`、屏后之语 `pinghou_zhiyu` 和累计露相分档：两证俱全且零露相进入知己路线；至少一证且露相少于三次进入可脱身路线；其他情况进入败露路线。门口选项仍会影响最终结果，不应将进入路线直接等同于必得对应结局。

## 7 素材与音频规范

| 用途 | 运行时资源 |
|---|---|
| 入画演出 | `game/videos/entry.webm` |
| 宴会循环 | `game/videos/menu_bg.webm` |
| 视频静帧回退 | `game/images/backgrounds/crowd.jpg` |
| 人物立绘 | `game/images/characters/*.png` |
| 启动古画 | `game/gui/ancient_painting.jpg` |
| 菜单新画 | `game/gui/main_menu_still.jpg` |
| 加载主视觉 | `夜宴谜局/web-presplash.jpg` |
| 氛围声 | `game/audio/banquet_amb.ogg` |

环境音由 splashscreen 以音量 0.4 启动循环。入画视频原有音轨与氛围声是否叠加、切到宴会后是否音量突变，需要实机试听。

旧 `char_*.webm` 与 `show_clip` 工具仍保留，第一至第四幕原有调用已移除。不要为清理本轮代码而直接删除这些素材，以免影响后续演出或其他用途。

## 8 本地检查与运行

在 PowerShell 中切到项目目录：

```powershell
Set-Location -LiteralPath 'D:\chatgpt\hxz'
& '.\renpy-8.3.3-sdk\renpy.exe' '夜宴谜局' lint --error-code
git diff --check
```

无显示环境可给 lint 设置临时环境变量：

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
& '.\renpy-8.3.3-sdk\renpy.exe' '夜宴谜局' lint --error-code
```

图形测试应在新的终端运行，或先清除这两个变量：

```powershell
Remove-Item Env:SDL_VIDEODRIVER -ErrorAction SilentlyContinue
Remove-Item Env:SDL_AUDIODRIVER -ErrorAction SilentlyContinue
& '.\renpy-8.3.3-sdk\renpy.exe' '夜宴谜局'
```

当前已有 lint 与差异检查通过记录；未完成图形端和浏览器端全流程验证。完整操作验收按 `工作流.md` 的 A01—A17 执行。

## 9 自动构建与发布

当前 `pages.yml` 在 main 推送时，只有修改游戏目录、工作流文件或网页模板补丁才自动构建；也支持手动 workflow_dispatch。只改本文或 `工作流.md` 不会自动部署。

执行顺序：

1. checkout 仓库。
2. 下载固定版本 8.3.3 SDK 与网页支持组件。
3. 将游戏复制为 ASCII 路径 `yeyan_game`。
4. 执行 `.github/web_index_patch.py` 修补 SDK 网页模板并替换加载图。
5. 执行 `lint --error-code`；失败则停止。
6. 执行 launcher `web_build`，生成 `site`。
7. 配置 Pages 并上传 artifact。
8. deploy 作业在 build 成功后发布。

仓库 Pages 应使用 GitHub Actions 作为来源。更换加载图生成脚本后，应重新生成并提交 `web-presplash.jpg`；CI 不会自动运行 `make_presplash.py`。

提交时显式选择文件，先检查暂存 diff，避免把本轮之前已经存在的根目录素材删除一并提交。新文件 `guest_staging.rpy` 和 `gui/ancient_painting.jpg` 必须纳入提交，否则本机检查通过也无法保证 CI 成功。

## 10 故障定位

| 症状 | 首查位置 | 处理方向 |
|---|---|---|
| 加载仍显示混合图 | presplash 生成结果、模板补丁、网页缓存 | 检查发布产物和缓存，不只修改游戏 screen |
| 菜单仍为视频 | main_menu 中的 add | 确认使用新画静帧 |
| 场景视频被静图盖住 | act_scenes 中全屏 add | 移除不必要静图覆盖 |
| 视频黑屏或不动 | Movie 路径、文件是否提交、浏览器播放 | 检查静帧回退与实际加载结果 |
| 人物点不到或点错 | dot 热区、叠放顺序、当前幕条件 | 调整身体区域及与物件重叠范围 |
| 点击出现全屏特写 | 各幕残留 show_clip 调用 | 保持宴会底层，使用 guest_forward |
| 人物起点不对 | guest_forward 参数 | 对照实际视频帧调整底部锚点 |
| 介绍时报字典错误 | guest_profiles 与 tag | 补齐人物映射 |
| 介绍每次都出现 | flags 初始化与 introduced 标记 | 检查是否误调用 reset_all_state |
| 对话结束立绘残留 | 正常及提前退出分支 | 补齐相应 hide 或场景清理 |
| 背景仍有离席人物 | 视频本身 | 制作状态视频或空场与人物分层 |
| CI 本地不同 | 新素材是否提交、SDK 与路径大小写 | 对照干净检出及构建日志 |

## 11 后续技术整理

优先完成实机验收，再按发现的问题实施以下整理：

- 将人物 tag、热区、脚底起点和介绍集中为结构化配置，减少两处坐标不一致。
- 为人物与物件显式声明目标类型和命中范围，取消依赖提示文案推断。
- 审查场景 Movie 的重启行为，按实际需求决定是否实现持续播放。
- 如需真实走出画面，制作空场背景与独立人物动作资源。
- 将 presplash 生成脚本的来源帧迁移到稳定路径，消除临时目录依赖。
- 修正 script.rpy 等文件遗留的“启动直接进菜单”旧注释，以及 README 中与当前版本不一致的历史说明。
- 现有 `config.version` 为 0.2，而 README 含后续版本说明；下一次正式发布前统一版本号并记录发布日期。

上述项目是待处理项，不代表本轮已经实现。本次文档交付不包含 Git 提交、推送或线上发布。
