<div align="center">

# 电玩城捕鱼源码 | 街机捕鱼合集与运营后台 | Cocos2d-x + JS + Python Twisted

**3 大独立鱼场（1 倍 / 30 倍 / 300 倍炮）· 4 款经典街机小游戏 · 完整大厅社交商城 · Python / Twisted + MySQL + 21 分片 Redis · Vue2 + EasyUI 运营后台**

[在线文档站](https://alibabamayun888.github.io/arcade-fishing-city-source/) · [功能与能力](https://alibabamayun888.github.io/arcade-fishing-city-source/features.html) · [架构与目录](https://alibabamayun888.github.io/arcade-fishing-city-source/architecture.html) · [部署与构建](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html) · [常见问题](https://alibabamayun888.github.io/arcade-fishing-city-source/faq.html)

[![GitHub stars](https://img.shields.io/github/stars/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/network/members)
[![GitHub issues](https://img.shields.io/github/issues/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/issues)
[![License](https://img.shields.io/github/license/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/blob/main/LICENSE)
[![Site](https://img.shields.io/badge/site-online-0284c7?style=for-the-badge)](https://alibabamayun888.github.io/arcade-fishing-city-source/)

</div>

---

简体中文 | [繁體中文](README.zh-TW.md) | [English](README.en.md) | [项目主页](https://alibabamayun888.github.io/arcade-fishing-city-source/)

**电玩城捕鱼（Arcade Fishing City）** — 一套电玩城模式的街机捕鱼游戏工程与技术资料，包含 **3 个独立鱼场**、**4 款经典街机小游戏**、**完整大厅系统**与 **Vue2 + EasyUI 运营后台**。客户端采用 **Cocos2d-x 3.16 + JavaScript（SpiderMonkey 绑定）** 与 **Cocos Studio 2.1**，服务端采用 **Python 2.7 / PyPy 2.5（Twisted 异步框架）+ MySQL 5.7 + Redis（21 实例分片）**，运营后台采用 **Python + Twisted + Vue2 + EasyUI**。

适合用作**电玩城捕鱼游戏架构参考**、**Cocos2d-x + Python Twisted 联调研究**、**捕鱼数值与后台风控设计**与**二次开发起点**。

> **开源与商业版本说明（请先阅读）**
> 本仓库文档与开源部分以 [MIT License](LICENSE) 发布；完整未加密可部署商业工程（含全部客户端工程、服务端业务源码、数据库脚本与运营后台源码）通过商业授权单独提供，详见 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)。

---

## 在线文档

| 页面 | 内容 |
| --- | --- |
| [首页](https://alibabamayun888.github.io/arcade-fishing-city-source/) | 项目总览、核心特性、产品截图预览、常见问题 |
| [功能与能力](https://alibabamayun888.github.io/arcade-fishing-city-source/features.html) | 3 大鱼场、4 款街机小游戏、大厅系统与运营后台逐项拆解 |
| [架构与目录](https://alibabamayun888.github.io/arcade-fishing-city-source/architecture.html) | 客户端、HTTP/TCP 网关、Twisted 服务端与 21 分片 Redis 架构 |
| [部署与构建](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html) | 运行环境要求、Android NDK 编译、服务端与后台部署清单 |
| [常见问题](https://alibabamayun888.github.io/arcade-fishing-city-source/faq.html) | 技术选型、部署依赖、数值平衡、开源范围与商业授权 |

---

## 系统架构图

![电玩城捕鱼系统技术架构图：Cocos2d-x 3.16+JS 客户端、HTTP/TCP 通信协议层、Python Twisted 服务端、21 实例 Redis 分片与 MySQL 5.7、Vue2+EasyUI 运营后台](docs/assets/img/architecture-flow.png)

---

## 电玩城捕鱼功能清单

### 1. 捕鱼核心玩法（3 大独立鱼场）

- **三大独立渔场**：**新手海滩**（1 倍炮）、**深海巨兽**（30 倍炮）、**幽灵船长**（300 倍炮）
- **炮台与技能系统**：炮台升级、换炮、倍率切换；冰冻、锁定、自动开炮、核弹、激光、号角等技能道具
- **丰富鱼种与事件**：常规鱼群刷新、海盗厨师 / 章鱼 BOSS、鱼潮阵型、黄金鲨、年兽等特殊鱼
- **多人实时同桌**：实时结算、随机掉落钻石 / 道具、新手引导与任务推进、席位等待、聊天与表情

### 2. 街机小游戏（4 款）

- **经典大丰收（水果机）**：8 种水果押注、彩池累积、开奖动画与历史记录
- **欢乐小丑**：转盘抽奖与奖池倍增玩法
- **红黑大战**：红黑对抗押注、实时奖池开奖
- **水浒传**：水浒主题经典连线街机押注

### 3. 完整大厅与商业化系统

- **账号与登录**：游客登录 / 账号登录 / 用户协议
- **商城与充值**：买金币（7 档）、买钻石（8 档）、充点小钱首充 10 倍回馈、贵族月卡、VIP 特权
- **兑奖商城**：支持话费卡、京东卡等实物 / 卡密通过捕鱼勋章兑换
- **任务与签到**：每日签到、本月签到日历、新手任务、每日任务、成长任务
- **排行榜与仓库**：财富榜 / 经验榜 / 魅力榜；仓库道具管理、技能购买与好友赠送
- **社交与活动中心**：好友列表 / 申请 / 消息、一键点赞、邀请奖励、土豪发红包、成长大礼包、聊天、跑马灯与全服公告

### 4. 运营后台（Vue2 + EasyUI）

- **数据概览看板**：当前在线、注册用户、今日新增、金币/钻石总量、充值笔数与总额、平台总输赢（每 15 秒刷新）
- **用户与资产管理**：玩家列表、精准搜索、**资产调整（金币 / 钻石测试发放）**
- **留存与付费分析**：次日 / 3 日 / 7 日 / 15 日留存率统计，每笔充值明细与总额对账
- **渔场与鱼儿参数**：在线调节鱼种血量、倍率与渔场状态
- **输赢控制调节**：支持单玩家 `win` / `lose` 模式 + 生效时长配置，动态调整命中率（用于测试与数值平衡）
- **安全与运维**：管理员权限管理、全量操作日志留痕、配置管理、运行日志与 `hotfix` 热更（原 `webmgr`）

---

## 技术栈

| 层 | 技术选型 | 说明 |
| --- | --- | --- |
| 客户端 | Cocos2d-x 3.16 + JavaScript（SpiderMonkey 绑定）、Cocos Studio 2.1（`.csb` 界面） | 跨平台 2D 街机渲染与热更界面布局 |
| 服务端 | Python 2.7（推荐 PyPy 2.5）+ Twisted 异步框架 | 高并发异步网络循环与房间状态管理 |
| 存储与缓存 | Redis（21 个实例分片）+ MySQL 5.7 | 分片承担实时席位/排行/缓存，MySQL 持久化流水与账号 |
| 通信协议 | HTTP（登录 / 网关 / 公告）+ 自定义 TCP 长连接（实时捕鱼 / 小游戏） | 弱网重连与低延迟同步 |
| 运营后台 | Python + Twisted + Vue2 + EasyUI | 数据看板、留存分析、鱼儿参数与热更管理 |
| 客户端构建 | Android NDK r10e + Apache Ant + JDK 8 | Android APK 编译打包工具链 |

---

## 工程目录概览

```text
arcade-fishing-city-source/
├── .github/
│   ├── assets/social-preview.png      # GitHub 仓库社交预览图 (1280×640)
│   └── workflows/
│       ├── ci.yml                     # 仓库基础文件与 SEO 校验工作流
│       └── pages.yml                  # GitHub Pages 自动构建发布工作流
├── docs/                              # GitHub Pages 多语言 SEO 文档站
│   ├── index.html                     # 简体中文首页（含 JSON-LD 结构化数据）
│   ├── features.html                  # 功能与能力清单页
│   ├── architecture.html              # 系统架构与技术分层页
│   ├── deployment.html                # 环境依赖与部署构建页
│   ├── faq.html                       # 常见问题页
│   ├── en/                            # English 文档页
│   ├── zh-tw/                         # 繁體中文文件頁
│   ├── assets/                        # 站点样式、图标、OG 封面与架构图
│   ├── Assets/screenshots/            # 12 张游戏与后台实机截图
│   ├── robots.txt                     # 搜索引擎抓取规则
│   └── sitemap.xml                    # 多语言站点地图
├── scripts/check-seo.py               # 站点 SEO 与链接一致性检查脚本
├── README.md                          # 简体中文项目说明
├── README.zh-TW.md                    # 繁體中文專案說明
├── README.en.md                       # English README
├── LICENSE                            # MIT 开源许可
├── COMMERCIAL-LICENSE.md              # 完整商业工程授权说明
└── _config.yml                        # Jekyll 兜底配置
```

> 完整商业工程内部按 `client/`（Cocos2d-x + JS 源码与 `.csb` 资源）、`server/`（Twisted 渔场与小游戏服务）、`webmgr/`（Vue2 + EasyUI 运营后台）与 `sql/`（MySQL 初始化脚本）组织。

---

## 📱 产品截图预览

<table>
  <tr>
    <td><img src="docs/Assets/screenshots/1111.png" alt="电玩城捕鱼渔场选择主大厅：新手海滩1倍炮、深海巨兽30倍炮、幽灵船长300倍炮" width="380"><br/><sub>游戏主大厅 · 三大独立鱼场（1x / 30x / 300x）</sub></td>
    <td><img src="docs/Assets/screenshots/4444.png" alt="电玩城捕鱼街机小游戏厅：经典大丰收水果机、欢乐小丑、红黑大战、水浒传" width="380"><br/><sub>街机游戏厅 · 4 款经典小游戏</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/6666.png" alt="深海捕鱼实时对战界面：黄金锤头鲨、魔鬼鱼、剑鱼与冰冻锁定技能" width="380"><br/><sub>捕鱼战斗 · 黄金锤头鲨与技能连击</sub></td>
    <td><img src="docs/Assets/screenshots/99999.png" alt="电玩城捕鱼BOSS实战场景：章鱼厨师BOSS、鲸鲨与黄金鲨" width="380"><br/><sub>BOSS 出场 · 章鱼厨师与鲸鲨鱼潮</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/88888.png" alt="多人同桌捕鱼场景：新手任务升级炮台、激光与自动开炮功能" width="380"><br/><sub>多人同桌 · 新手任务与炮台升级</sub></td>
    <td><img src="docs/Assets/screenshots/101010.png" alt="捕鱼鱼潮阵型与美人鱼小汐钻石掉落引导" width="380"><br/><sub>鱼潮阵型 · 钻石掉落与炮台解锁引导</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/463643.png" alt="捕鱼新手开炮教学与换炮图鉴设置侧边栏" width="380"><br/><sub>新手教学 · 换炮 / 图鉴 / 连续开火</sub></td>
    <td><img src="docs/Assets/screenshots/2222.png" alt="电玩城捕鱼精彩活动中心：邀请奖励、每日任务、土豪发红包、成长大礼包" width="380"><br/><sub>活动中心 · 邀请奖励 / 红包 / 礼包</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/3333.png" alt="捕鱼背包仓库界面：锁定、冰冻、狂暴、核弹、号角道具购买与赠送" width="380"><br/><sub>背包仓库 · 技能道具与好友赠送</sub></td>
    <td><img src="docs/Assets/screenshots/5555.png" alt="电玩城捕鱼贵族月卡特权弹窗：每日金币钻石、自动开炮与VIP专属炮台" width="380"><br/><sub>贵族月卡 · VIP 专属炮台与每日特权</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/7777.png" alt="电玩城捕鱼充点小钱首充10倍回馈大礼包界面" width="380"><br/><sub>首充礼包 · 10 倍回馈道具组合</sub></td>
    <td><img src="docs/Assets/screenshots/1111111.png" alt="捕鱼电玩城运营后台数据概览：在线人数、注册用户、金币钻石总量、留存与输赢控制" width="380"><br/><sub>运营后台 · 数据概览与数值风控</sub></td>
  </tr>
</table>

---

## 适用场景

- 街机捕鱼 + 多款小游戏一体化电玩城架构学习与技术选型参考
- Cocos2d-x 3.16 + SpiderMonkey JS 绑定与 Cocos Studio `.csb` 工程研究
- Python + Twisted 高并发长连接与 21 分片 Redis 缓存架构参考
- 游戏运营后台（Vue2 + EasyUI）数据看板、留存统计与单点数值调控方案参考

---

## 常见问题

**Q：项目使用了什么客户端与服务端技术栈？**
A：客户端采用 Cocos2d-x 3.16 + JavaScript（SpiderMonkey 绑定）和 Cocos Studio 2.1；服务端基于 Python 2.7（推荐 PyPy 2.5）+ Twisted 异步框架，存储层采用 MySQL 5.7 与 21 个 Redis 实例分片。

**Q：运营后台可以控制哪些参数？**
A：后台提供实时数据看板（在线、注册、新增、金币/钻石总量、充值明细、平台总输赢）、次日/3日/7日/15日留存分析、玩家金币/钻石调整、鱼种血量与倍率在线调整、单玩家 `win/lose` 模式与时长调节、管理员权限、操作日志与 `hotfix` 热更。

**Q：本仓库包含可直接打包的完整商业工程吗？**
A：本仓库用于项目展示、架构说明与文档索引（MIT License）。完整未加密客户端工程、服务端业务代码、数据库脚本与商业部署支持请通过下方联系方式获取。

**Q：如何搭建移动端构建环境？**
A：Android 端使用 Android NDK r10e + Ant + JDK 8 编译原生工程；具体环境依赖与部署流程见 [部署与构建指南](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html)。

---

## 相关搜索

电玩城捕鱼源码 · 街机捕鱼游戏源码 · Cocos2d-x 捕鱼 · JavaScript 捕鱼游戏 · Python 捕鱼服务端 · Twisted 游戏服务器 · 水果机源码 · 大丰收水果机 · 欢乐小丑转盘 · 红黑大战源码 · 水浒传街机 · 街机小游戏合集 · 捕鱼运营后台

---

## 联系方式与商业合作

- Telegram：[@alibabama401](https://t.me/alibabama401)
- Email：<ttpoker40@gmail.com>
- GitHub：[@alibabamayun888](https://github.com/alibabamayun888)

---

## 许可与合规

本仓库开源部分代码与文档以 [MIT License](LICENSE) 发布，可自由用于学习、研究与二次开发；完整商业工程见 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)。商业部署前请自行确认所在地区关于网络游戏版号、虚拟货币兑换、支付结算与未成年人防沉迷的合规要求。

---

## 相关链接

- [Arcade Fishing City 在线文档站](https://alibabamayun888.github.io/arcade-fishing-city-source/)
- [提交问题与建议（Issues）](https://github.com/alibabamayun888/arcade-fishing-city-source/issues)
