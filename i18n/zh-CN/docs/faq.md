# 常见问题

[English](../../../docs/faq.md) · 简体中文 · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · [Bahasa Indonesia](../../id/docs/faq.md) · [Italiano](../../it/docs/faq.md) · [Svenska](../../sv/docs/faq.md) · [Polski](../../pl/docs/faq.md) · [Shqip](../../sq/docs/faq.md)

## 20 个智能体会不会把同一个缺陷找 20 遍？

不会。在 LocalSend 上，103 份报告对应 46 个不同的缺陷，其中 29 个只被一个智能体发现，包括唯一的阻断级缺陷（[见这次运行](../../../docs/runs/localsend-20.md)）。从右到左的缺陷只来自两个阿拉伯语角色，平板的缺陷只来自四台平板。重复的都是人人都会遇到的全局状态，比如空的设备列表。

## 要花多少钱？

公开仓库的 GitHub runner 免费，包括 macOS。在[这些运行](../../../docs/runs/)中，每个智能体的模型用量为 0.15 到 0.55 美元，20 台手机大约 5 美元。如果使用 Claude 订阅，运行会计入你套餐的用量，不会另外收费。想省钱，可以用 `model=haiku` 或其他服务商的模型：见 [docs/cheaper-models.md](../../../docs/cheaper-models.md)。

## 一次运行要多久？

每个智能体探索 1 到 18 分钟。AnkiDroid 的 10 个 Android 智能体从开始到最后一份报告不到 10 分钟。LocalSend 的 20 台设备用了 69 分钟（含构建），因为免费计划同时只能运行 5 个 macOS 任务。

## 需要 Mac 吗？

不需要。一切都在 GitHub 的 runner 上运行：Android 用 Linux，iOS 用 macOS。你只需要 `gh` 命令行工具，以及 Claude 订阅或 API 密钥，其余的交给 `./setup.sh`（Windows 上是 `.\setup.ps1`）。

## 两次运行的结果会一样吗？

不会。每个智能体都在探索，两次运行不会走同一条路：会发现同类的缺陷，但不是同一份清单。回归测试请继续使用脚本化测试（Maestro、Appium），参见[对比](../../../docs/compare.md)。

## 我的报告是公开的吗？

不是。公开仓库的日志是公开的，所以报告、截图和视频在离开 runner 之前就已用你的密钥加密，只有你能解密。手机内会屏蔽统计分析域名。请使用测试账号，不要用真实账号。详见 [PRIVACY.md](../../../PRIVACY.md)。

## 可以测试闭源应用吗？

可以。在私有仓库中运行这个工作流，用只读的 `SOURCE_REPO_TOKEN` 访问你的应用仓库，或者让 `android_build` 和 `ios_build` 下载预构建的 APK 或 .app。私有仓库会消耗你的 Actions 分钟数，macOS 的分钟按十倍计算。

## 可以自己定义角色吗？

可以。一个角色就是 [personas.json](../../../personas.json) 里的几行：设备、系统版本、语言、字号、深色模式、位置、这个人是谁，以及想做什么。`device` 里有几个可选设置：`"increase_contrast": true`（iOS 上的“增强对比度”，Android 上的高对比度文字）、`"reduce_motion": true`（iOS 和网页：Android 模拟器本来就关闭了动画）、`"color_filter"`（`"protanopia"`、`"deuteranopia"` 或 `"tritanopia"`，应用到 Android、iOS 和网页的截图上）和 `"network"`（`"slow"` 或 `"flaky"`，仅限 Android 模拟器）。

## 它会出什么错？

它有时会看错屏幕：LocalSend 的 20 个智能体中有 3 个把模拟器的英文键盘当成了应用的一部分。每个智能体只探索几分钟，覆盖主要路径，而不是大型应用的每个角落。每个发现都附带编号截图，提交之前请先核对。

## 限制

- 公开仓库的 GitHub runner 免费：同时约 20 个任务，其中 macOS 5 个。
- 对于有 5 小时用量上限的套餐，20 个智能体大约 15 分钟就能用完：每批运行 6 到 10 个。
- 托管 runner 应该用于仓库自身的项目。闭源应用请在你的私有仓库或自己的 Mac 上运行这个工作流。

## 工作原理

<p align="center"><img src="../../../assets/how-it-works.svg" alt="工作原理：一个工作流构建应用，然后每个角色一台模拟器和一个智能体，报告加密，汇总在你的电脑上生成" width="100%"></p>

- **角色**决定设备：型号、系统版本、字号、深色模式、语言、位置。
- **每个智能体三个工具**：查看屏幕（带点击坐标）、手势、输入文字。
- **每个屏幕都做无障碍检查**：没有名称的控件，以及小于 48 dp（Android）或 44 pt（iOS）的触控目标，由智能体在截图上确认。
- **结果加密**：公开仓库的日志是公开的，所以一切都用你的密钥加密。
- **手机内屏蔽统计分析**，测试不会碰到你的真实数据。
- **在你的电脑上生成一份汇总**：设置 `SUMMARY_GROUPING=1` 后，Claude 把描述同一缺陷的报告归并起来（用你自己的 Claude 登录调用一次），你能看到每个缺陷被多少个角色遇到，以及哪些角色发现了哪类问题。设置 `SUMMARY_WEBHOOK_URL` 后，还会从你的电脑把一份简短版本发到你的 Slack 或 Discord webhook。
- **在你的电脑上生成 issue 草稿**：`python3 scripts/draft_issues.py runs/<id>` 为 `SUMMARY.md` 里的每个发现预览一个 GitHub issue，加上 `--create --repo OWNER/REPO` 后用 `gh` 创建你确认的那些。
- **每次推送都会测试**，离线、无需手机：无障碍检查、角色矩阵、汇总、加密结果（[tests/](../../../tests/)）。

## 为什么不用 Maestro、Appium 或 agent-device？

它们运行你写好的测试。这些智能体寻找没人想到要测的东西。

| | mobile-agent-testers | Maestro、Appium、Detox、e2e |
|---|---|---|
| 你要写的 | 什么都不用：从列表里选角色 | 流程或测试代码 |
| 能发现 | 中断的流程、静默的错误、漏翻的文字、大字号下的布局、深色模式、令人困惑的文案 | 每个测试所检查的内容 |
| 每次结果相同 | 否：每次都在探索，所以请查看截图 | 是 |

[agent-device](https://github.com/callstackincubator/agent-device) 让一个编程智能体操作一台模拟器。本项目运行完整的测试会话：构建应用，给每个角色分配自己的设备，并收集加密的报告。发布前用智能体，回归测试用脚本化流程。

完整对比，包括 Firebase Test Lab Robo、mobile-mcp、phonedriver 和真人 Beta 测试员：[docs/compare.md](../../../docs/compare.md)（英文）。
