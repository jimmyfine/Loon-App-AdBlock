<img align="right" src="AppStore.png" alt="App Store" width="78">

# 精选App去广告合集

为 iOS 和 iPadOS 版 Loon 整理的在线插件。覆盖 **272 款 App**，主要处理开屏、弹窗、横幅与信息流推广。2026 年 12 月 30 日复核。

**[一键导入 Loon](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fjimmyfine%2FLoon-App-AdBlock%2Fmain%2FSelectedApps.lpx)**　·　[查看插件](SelectedApps.lpx)　·　[逐款查询](AUDIT.md)　·　[排除记录](EXCLUDED.md)　·　[脚本与校验值](SCRIPTS.md)

## 使用方法

1. 在安装了 Loon 的设备上用 Safari 打开上面的导入链接。也可以在 Loon 的插件管理中添加下面的完整订阅地址。
2. 先停用拦截相同 App 的其他插件。需要 HTTPS 过滤时，先查看[各 App 涉及的域名](AUDIT.md)，再按需启用复写、脚本与 MitM。MitM 需要安装并信任 Loon 在本机生成的证书。
3. 保存后重新打开目标 App。旧开屏素材可能来自本地缓存，可用 App 内的缓存清理功能。以后在 Loon 内更新这条订阅即可取得仓库的新版本。

```text
https://raw.githubusercontent.com/jimmyfine/Loon-App-AdBlock/main/SelectedApps.lpx
```

建议使用[最新版 Loon](https://apps.apple.com/app/id1373567447)。插件采用 [.lpx 格式](https://nsloon.app/docs/Plugin/)、[复写 v2](https://nsloon.app/docs/Rewrite/rewrite_v2/) 和[脚本 v2](https://nsloon.app/docs/Script/script_v2/)，最低版本声明为 3.5.4 (1028)。`#!source` 校验完整下载地址，使用代理前缀、镜像或附加查询参数可能无法安装。

## 生效范围

| 项目 | 内容 |
| --- | --- |
| 域名拦截 | 65 条，包括 64 条精确域名和 1 条 Pixiv 广告域名后缀 |
| 复写 | 378 条，含 46 个 jq 表达式与 20 个 JSON 模拟响应 |
| 脚本 | 101 个调用，依赖 49 个固定到具体 Git 提交的脚本 |
| MitM | 391 个明确列出的主机名，无通配符。涉及银行、支付、电商等服务 |
| 开关 | 251 款 App 可单独控制复写与脚本。其余 21 款仅使用域名拦截 |

**隐私与兼容性**　MitM 会让 Loon 在本机解密所列主机的 HTTPS 流量，包括同一主机上的其他路径。开启后，匹配规则的脚本可以读取对应请求或响应。只在信任这些来源且接受相应范围时启用。部分 App 有证书固定机制，可能出现连接异常。

单款开关不会撤销 `[Rule]` 拦截或缩小 `[Mitm]`。如遇登录、支付、首页加载等异常，请先停用整个插件并重新打开 App。根据[上游提示](https://t.me/Aa28413761/2389)，霸王茶姬的复写与脚本默认关闭。部分规则也会隐藏推广卡片、活动入口或推荐内容。YouTube 仅处理广告统计请求，不承诺拦截视频贴片。

## 覆盖与验证

整理了[广告必须死频道](https://t.me/s/Aa28413761)从 2022-05-15 到 2026-12-29 可见的 1,576 条公开消息。将多次投稿、迁移和更名记录归到同一 App，共列出 370 个候选项。只采用能对应单款 App 的正文规则或独立文件，未导入多应用合集、通用广告联盟列表，也未添加签到任务或会员解锁功能。

[频道维护说明](https://t.me/Aa28413761/2330)说明了独立文件的更新方式。对能在频道找到对应投稿的 App，逐一核对[按 App 维护的目录](https://github.com/fmz200/wool_scripts/blob/d9154b4564681bb5de175adf5b9b87dcb18362fe/README-RULE.md)，只选取所需的单项文件。未批量导入目录中的其余应用。部分来源曾从旧合集拆分，具体引用见[逐款记录](AUDIT.md)。

**已通过 Loon 原生语法校验和离线回归测试。** 复核涵盖依赖下载、域名解析、规则匹配、脚本空输入、选定公开资源与响应样例。没有逐款运行当前版本 App，也没有读取个人流量。广告接口可能按地区、版本或账号变化。被删除的消息和无法读取的附件不在可验证范围内。

## 复查发布文件

在下载的仓库目录中运行 `python3 verify.py` 可核对插件、图标和脚本清单的摘要，并检查参数、重复规则与 MitM 主机名。使用 `python3 verify.py --online` 可以再下载比对线上文件，不执行远程脚本。此工具只需 Python 3 标准库。检查旧提交时，当前订阅文件可能已更新。

## 来源与许可

感谢频道投稿者及各独立规则和脚本的作者，包括奶思（fmz200）、杏九（xingjiu29）、nekosayax、Hey-sayiwanna、ZenmoFeiShi、chaoscard、Tag36、Masamisuki、androidcn、Yuheng0101、Aioneas、zirawell、kokoryh 等。逐项上游链接见[来源表](AUDIT.md)和[脚本清单](SCRIPTS.md)。

引用自 [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts/tree/d9154b4564681bb5de175adf5b9b87dcb18362fe) 的部分遵循其 [GPL 第 3 版许可](COPYING)。2026-12-30 进行了筛选、去重、语法迁移、匹配范围收窄及响应处理调整。插件以可编辑文本提供。其他上游作品保留各自署名与许可。App Store 图标归 Apple 所有，使用 [Wikimedia Commons 提供的图像](https://commons.wikimedia.org/wiki/File:App_Store_%28iOS%29.svg) 作为插件标识。
