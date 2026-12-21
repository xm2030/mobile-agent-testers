<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 个 AI 测试员，20 台不同的手机，在 GitHub 的免费运行器上并行测试。**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[应用实例](docs/examples.md)** · **[仪表盘演示](https://pierridotite.github.io/mobile-agent-testers/)** · **[对比](../../docs/compare.md)** · **[常见问题](docs/faq.md)** · **[角色](../../personas.json)** · **[参与贡献](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · 简体中文 · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md)</sub>

<sub>基于 ECR 的智能体测试工具系列： **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [主页](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

<sub>本页译自英文版，可能稍有滞后，以 [README.md](../../README.md) 为准。</sub>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="发布视频，26 秒。先是 20 个 AI 测试员同时使用 LocalSend 的真实录屏：10 台 Android 模拟器和 10 台 iOS 模拟器，14 种语言，每台手机显示它报告的问题数量，共 103 个。然后是仪表盘中演示应用的地图：所有页面，每位测试者一条彩色车道，一个变成测试的缺陷，以及一条无需模型的回放路径。点击打开带声音的视频。" width="100%"></a><br>
<sub>手机画面是 LocalSend 那次运行的真实录屏，地图是仪表盘中的<a href="../../demo-app/">演示应用</a>。 <a href="../../assets/launch-video.mp4">带声音的视频（MP4）</a> · <a href="../../assets/localsend-20.mp4">20 台手机的完整录屏</a> · <a href="../../docs/runs/localsend-20.md">逐台设备查看这次运行</a></sub></p>

**简而言之。** 无需编写测试脚本。每个测试员都是一个 Claude Code 智能体，在 GitHub Actions 上拥有自己的 iOS
模拟器或 Android 模拟器。它扮演一个角色（瑞典语、最大字号的 iPhone SE，字体 200% 的 Pixel 7，
德语 iPad，从右到左的阿拉伯语……），像新用户一样使用你的应用（或者按你的要求测某个功能），并写出带截图的缺陷报告。
支持 Flutter、React Native、Expo、原生 Kotlin 和 Swift、Kotlin Multiplatform、Capacitor 和 .NET MAUI。

**它不是什么。** 它不能替代支付、登录或数据完整性的 E2E 测试：智能体的运行不是确定性的，发现也可能有误，所以请让它不阻塞流水线。它不保证覆盖率，不测试应用的性能或安全，也不是免维护的：brief 和保存的轨迹需要随应用更新。[docs/scope.md](../../docs/scope.md)

> [!TIP]
> **要测试网站？**[web-agent-testers](https://github.com/pierridotite/web-agent-testers) 从 Claude Code 启动扮演角色的测试员，在桌面和手机浏览器中使用你的网站，并把每条路径变成一个 Playwright 测试。

## 快速开始

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # 密钥对 + secrets + Claude 令牌（Windows：.\setup.ps1）
gh workflow run agent-testers.yml     # 演示：2 个 Android + 2 个 iOS 测试员，约 20 分钟
bash scripts/collect.sh <run id>      # 解密报告并归并重复项：runs/<id>/SUMMARY.md
```

然后在你自己的应用上：

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

或者让 Claude 为你的应用完成设置：

```
/plugin marketplace add pierridotite/mobile-agent-testers
/plugin install mobile-agent-testers@mobile-agent-testers
```

全部参数（构建、任务说明、复现 bug、更便宜的模型、构建参数、录屏）和支持的框架：[docs/configuration.zh-CN.md](docs/configuration.md)

<details>
<summary>演示运行能找到什么</summary>

演示应用里有 [11 个故意埋下的缺陷](../../demo-app/BUGS.md)。在[一次运行](../../docs/runs/)中，4 个演示测试员找到了其中 9 个（每个智能体 2 到 7 分钟，整次运行约 21 分钟，含构建），还发现了没人埋下的真实问题（一个按钮被 Android 导航栏挡住、重新启动后数据没有保留）。模型用量：4 个共 0.87 美元。

</details>

## 成本、时间与限制

在两次最大的公开运行（[LocalSend](../../docs/runs/localsend-20.md)、[AnkiDroid](../../docs/runs/ankidroid-10.md)）的 30 个 Sonnet 智能体上测得，每个智能体都计入：

- **每部手机的模型用量：** 中位数 0.27 美元，90 分位 0.48 美元，最高 0.56 美元。自 12 月削减缓存和工具后，同样的 LocalSend 智能体每个 0.14 美元（[成本页面](../../docs/runs/cost-2026-12.md)）。使用 Claude 订阅时，这部分计入你的套餐用量。
- **每部手机的智能体时间：** 中位数 4 分钟，90 分位 8 分钟，另加构建和每台设备的启动。GitHub 的 runner 对公开仓库免费；在私有仓库中，macOS 分钟按十倍计算。
- **停止规则：** 每个智能体最多 400 轮，每个 job 120 分钟，`block_hosts` 中的主机在手机内被屏蔽。
- **重复运行：** 同样的 10 个角色运行两次，花费 2.19 美元和 2.08 美元；已保存的路径在未改动的构建上回放，140 次中有 137 次得到录制时的结果；来自测试环境而不是应用本身的报告：LocalSend 103 条中 4 条，AnkiDroid 83 条中 17 条。两次运行能否找到相同的缺陷还没有测量。每个数字及其运行：[可靠性记录](../../docs/reliability.md)（英文）。

最常出问题的地方，以及每种情况如何显示在运行页面上而不是悄悄通过：[docs/failure-modes.md](../../docs/failure-modes.md)。回放智能体的路径仍是实验功能：LocalSend 上 10 条中有 4 条第一次就通过，AnkiDroid 上 10 条中 0 条，因为一个只在首次启动时出现的界面会让它们停下。

## 安全与数据

被测应用被视为不可信。每个智能体只能使用其 brief 中的工具（在自己的一次性模拟器上用 `adb`、一个截图脚本、一个输入脚本），只能写入 `results/`。报告、截图和轨迹在 runner 上用你的公钥加密；公开日志只显示计数和状态。没有服务器，也不会向你的应用添加任何东西。组件与信任边界：[docs/architecture.md](../../docs/architecture.md)。报告漏洞：[SECURITY.md](../../SECURITY.md)。

工具也测试自身：每次推送都在 Python 3.9 和 3.13 上运行 421 个离线测试，其中约 90 个针对这些边界（归档中的符号链接和 `..`、XML 实体、密钥从不出现在命令行、智能体允许使用的工具）。[docs/self-tests.md](../../docs/self-tests.md)

## 如何采用

1. **旁路运行：** 在发布构建上手动或定时运行，不接入你的流水线。阅读报告，判断是否值得这个成本。
2. **分拣：** 保留发现真实问题的 persona，为关键功能写一份 brief，把确认的发现转成 issue（[scripts/draft_issues.py](../../scripts/draft_issues.py)）。
3. **编译与回放**（Android，实验功能）：值得保留的 bug 会变成无需模型即可回放的 [Maestro](https://maestro.dev) flow（[docs/replay.md](../../docs/replay.md)）。

支持的版本（Python、模拟器 API 级别、iOS、Xcode、Maestro、Playwright、Claude Code）以及如何更新：[docs/support.md](../../docs/support.md)。要移除它，删除仓库及其密钥即可；报告、发现和编译后的 flow 在没有它的情况下依然可读（[退出成本](../../docs/support.md#exit-cost)）。

## 能做什么

每个角色像新用户一样探索你的应用，并报告一路上遇到的障碍，附带编号截图。一次运行也可以把一个功能从头测到尾、复现一个缺陷报告、生成改进报告、对比两个版本，或在手机上测试网站。每次运行选一种用法，用上面的参数设置。

<details>
<summary>六种用法，逐一说明</summary>

| 用法 | 你会得到什么 |
|---|---|
| **像新用户一样探索** （默认） | 每个角色都会努力完成自己的目标，并报告一路上遇到的障碍，附带编号截图。 |
| **把一个功能从头测到尾** | 用你自己的 brief 让每个智能体完整走一遍某个机制：分几步的预订、带撤销的编辑器、两个页面之间的同步。智能体会点按、长按、滑动和输入，离开应用再回来，重启应用检查保存了什么，或者打开深层链接直接进入这个功能；brief 还可以提高默认约 30 步操作的预算。[AnkiDroid 的 brief](../../briefs/ankidroid.md) 就发现新卡片的背面输入框被键盘挡住了。 |
| **在每台手机上复现一个缺陷报告** | 给出一个 issue 或复现步骤，每个智能体回答“是 / 否 / 不确定”，并附上截图（[briefs/reproduce.md](../../briefs/reproduce.md)）。 |
| **生成改进报告** | 每个角色把应用用一遍，然后说出在哪里犹豫、原本期待什么、最该先改什么，并标出领域和影响（[briefs/improve.md](../../briefs/improve.md)）。 |
| **对比两个版本** | 同一批角色分别使用两个分支或构建，最后得到一张表：目标是否达成、操作次数、评分、只在一个版本出现的问题（[docs/compare-versions.md](../../docs/compare-versions.md)）。适合在真正的 A/B 测试之前做检查，但不能代替 A/B 测试。 |
| **在手机上测试网站** | 同一批角色在手机浏览器里使用任意网站或 Web 应用，在免费的 Linux 运行器上运行（[配置](docs/configuration.md)）。 |

</details>

**使用更便宜的模型**：Claude Haiku，或任何兼容 Anthropic 接口的 API（OpenRouter、DeepSeek、Kimi、GLM、MiniMax、通义千问）。发现的质量取决于模型读截图的能力和推理能力（[docs/cheaper-models.md](../../docs/cheaper-models.md)）。

Maestro、Appium 运行你写好的测试。这些智能体寻找没人想到要测的东西：[对比](../../docs/compare.md)。

## 在一张地图上查看所有页面

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="仪表盘：应用的所有页面画在一张地图上，每个箭头上每位测试者一条彩色车道，每个页面一张热力图，右侧是选中的页面" width="100%"></a>

测试者到达过的所有页面，每位测试者的路径用各自的颜色显示，热力图显示他们点击的位置。在 Device 菜单中选择一台设备，即可按它的外形（手机或平板）查看页面和它自己的热力图。可以为页面添加评论，或把页面上的问题变成一项检查。

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="在浏览器中试用演示" width="190" height="54"></picture></a></p>

在你自己的运行结果上：`python3 scripts/dashboard.py runs/<id>`。它在你的机器上运行，结果不会离开你的机器（[docs/dashboard.md](../../docs/dashboard.md)）。

## 每个 bug 都变成一个测试

发现 bug 的测试者走过的路径，是任何脚本都不会写出来的。每个 Android 测试者都会把这条路径保存为一条轨迹，每次点击都以手指下的元素命名。加上 `-f replay_path=true`，智能体结束后会立即在同一部手机上无模型重放这条路径。在地图上添加的检查会让这个 bug 成为测试的一部分：bug 还在时重放显示 `bug`，修复后显示 `fixed`（[docs/replay.md](../../docs/replay.md)）。

轨迹遵循 Explore-Compile-Replay（ECR），这是我做的开放格式，把智能体的路径编译成 [Maestro](https://maestro.dev) 流程。目前仅支持 Android。ECR 有自己的仓库和一篇论文，论文用这些测试员在 LocalSend 上录下的轨迹做了测量：没有任何注入的回归以通过告终；在 26 份因文案改写而中断的轨迹中，有 25 份接受了只改一步的修复。

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
<br>
<sub><a href="https://github.com/pierridotite/explore-compile-replay#paper">引用（BibTeX）</a></sub>
</p>

## 真实运行

在开源应用上的真实运行，没有预先埋入任何缺陷。在 [LocalSend](https://github.com/localsend/localsend)（Flutter，10 万星）上，20 台手机、14 种语言，69 分钟发现了 46 个不同的缺陷，模型用量 4.62 美元。其中 1 个是阻断级：瑞典语、最大字号的 iPhone SE 上根本无法发送文字消息。

<details>
<summary>三次运行：LocalSend、AnkiDroid、Flutter 官方动画示例</summary>

| 应用 | 手机 | 智能体发现了什么 | 用时、模型用量 |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend)（Flutter，10 万星） | 20 台：10 台 Android、10 台 iOS，14 种语言 | 46 个不同的缺陷，其中 1 个阻断级：瑞典语、最大字号的 iPhone SE 上根本无法发送文字消息 | 69 分钟，4.62 美元 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android)（Kotlin，1.2 万星，发布版 APK） | 10 台 Android | 43 个不同的问题，比如字体 200% 时答题按钮被切掉一半，三种语言里“Get started”仍是英文 | 不到 10 分钟，4.69 美元 |
| [Flutter 官方动画示例](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 台 Android、1 台 iOS | 两个智能体各自报告了同一个拼写错误，还发现应用不支持深色模式 | 19 分钟，0.47 美元 |

</details>

在 LocalSend 上，46 个缺陷中有 34 个与字号和无障碍都无关：流程中断、静默失败、缺失的翻译、平板布局。截图、每个发现以及重新运行的命令：[docs/examples.zh-CN.md](docs/examples.md)。

**在自己的应用上跑过？**[把它加进这个列表](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml)：应用、手机、智能体发现了什么，再加一个公开链接（你的运行记录，或你在该应用仓库里提的 issue）。已向开发者报告过 bug 的应用排在前面。上榜后，把[徽章](../../docs/share.md#the-badge)放进你的 README。

## 参与贡献

[有一些 issue 等人认领](https://github.com/pierridotite/mobile-agent-testers/issues/9)，其中一部分是 [good first issue](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue)：新的人物角色、其他智能体 CLI、GitLab CI、翻译。认领时请在 issue 下留言，避免两个人做同一件事。[CONTRIBUTING.md](../../CONTRIBUTING.md) 说明了每项从哪里开始以及如何离线测试。PR 被合并了，或者在自己的应用上跑过？[来展示你的成果](../../docs/share.md)。

## 团队托管版（探索中）

这里的工作流会一直免费、开源、完整。我正在探索一个面向私有应用团队的托管版：包含 macOS 运行器（在私有仓库里，GitHub 把 macOS 的每一分钟按十分钟计算），以及一个网页面板，方便把报告分享给整个团队，包括产品经理。

对你的团队有用吗？[回答三个问题](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml)，或[在 LinkedIn 上联系我](https://www.linkedin.com/in/pierre-raffalli/)。已经在你的应用上跑过了？[告诉我它发现了什么、哪里卡住了](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml)。

## Star 历史

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## 致谢

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## 贡献者

感谢每一位贡献者。想参与？[从这里开始](../../CONTRIBUTING.md)。

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

由 Pierre Raffalli 制作 · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · MIT 许可证
