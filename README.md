# 电玩城捕鱼源码｜街机捕鱼合集与运营后台｜Cocos2d-x + JavaScript + Python

**电玩城捕鱼（Arcade Fishing City）** — 一款电玩城模式的街机捕鱼游戏源码，包含 3 个独立鱼场、4 款经典街机小游戏、完整大厅系统与运营后台。客户端采用 Cocos2d-x 3.16 + JavaScript（SpiderMonkey 绑定），服务端采用 Python 2.7（Twisted）+ MySQL 5.7 + Redis，后台采用 Python + Twisted + Vue2 + EasyUI。

**Arcade Fishing City Source** — An arcade-style fishing game source code with 3 independent fishing fields, 4 classic arcade mini-games, full lobby systems and an operations admin panel. Built with Cocos2d-x 3.16 + JavaScript, Python 2.7 (Twisted), MySQL 5.7, Redis, Vue2 and EasyUI.

简体中文 | [繁體中文](README.zh-TW.md) | [English](README.en.md) | [项目主页](https://alibabamayun888.github.io/arcade-fishing-city-source/)

捕鱼玩法 · 街机小游戏 · 大厅系统 · 运营后台 · 技术栈 · [相关搜索](#相关搜索)

---

## 相关搜索

电玩城捕鱼源码 · 街机捕鱼游戏源码 · Cocos2d-x 捕鱼 · JavaScript 捕鱼游戏 · Python 捕鱼服务端 · 水果机源码 · 大丰收水果机 · 红黑大战源码 · 水浒传街机 · 街机小游戏合集 · 捕鱼运营后台
## 电玩城捕鱼功能清单

### 捕鱼玩法

- 三个独立鱼场：**新手海滩**（1 倍炮）、**深海巨兽**（30 倍炮）、**幽灵船长**（300 倍炮）
- 炮台升级、换炮、倍率切换
- 冰冻、锁定、自动开炮、核弹、激光等技能道具
- 鱼群刷新、BOSS、鱼潮、特殊鱼（黄金鱼、年兽）
- 实时结算、掉落钻石/道具、新手任务推进
- 多人同桌、席位等待、聊天、表情

### 街机小游戏（4 个）

- **大丰收**（水果机）：8 种水果押注、彩池、开奖动画、历史记录
- **欢乐小丑**：转盘抽奖
- **红黑大战**：红黑押注、奖池
- **水浒传**：水浒主题押注

### 大厅系统

- 游客登录 / 账号登录 / 用户协议
- 商城（买金币 7 档、买钻石 8 档）
- 兑奖商城（话费卡、京东卡等，勋章兑换）
- 充值（充点小钱、贵族月卡、VIP 特权）
- VIP 系统、贵族月卡
- 每日签到、本月签到日历
- 新手任务、每日任务、成长任务
- 排行榜（财富榜/经验榜/魅力榜）
- 仓库（道具、技能、赠送）
- 社交（好友列表/申请/消息、一键点赞、添加好友、邀请奖励）
- 活动中心（邀请奖励、每日任务、土豪发红包、成长大礼包）
- 游戏大厅（四个小游戏入口）
- 聊天系统、跑马灯、公告、红包

### 运营后台

- **数据看板**：在线人数、注册用户、今日新增、金币/钻石总量、充值笔数与总额
- **用户管理**：玩家列表、搜索、**资产调整（金币/钻石测试发放）**
- **留存分析**：次日/3日/7日/15日留存率
- **付费信息**：每笔充值明细、充值总额
- **鱼儿参数**：鱼种血量、倍率在线调整
- **数值参数调节**：单玩家 win/lose 模式 + 时长，动态调整命中率（用于测试与平衡）
- **权限管理**：管理员增删、角色区分
- **操作日志**：所有后台操作留痕
- 配置管理、运行日志、hotfix 热更（原 webmgr）

---

## 技术栈

| 层 | 技术 |
|---|---|
| 客户端 | Cocos2d-x 3.16 + JavaScript（SpiderMonkey 绑定）、Cocos Studio 2.1（csb 界面） |
| 服务端 | Python 2.7（PyPy 2.5 推荐）+ Twisted 异步框架 |
| 存储 | Redis（21 个实例分片）+ MySQL 5.7 |
| 通信 | HTTP（登录/网关）+ 自定义 TCP 长连接（游戏） |
| 后台 | Python + Twisted + Vue2 + EasyUI |
| 构建 | Android NDK r10e + Ant + JDK 8 |

---

## 📱 产品截图预览

<table>
  <tr>
    <td><img src="docs/Assets/screenshots/1111.png" alt="捕鱼电玩城渔场选择界面" width="380"><br/><sub>游戏主大厅</sub></td>
    <td><img src="docs/Assets/screenshots/4444.png" alt="捕鱼电玩城小游戏界面" width="380"><br/><sub>多个小游戏</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/2222.png" alt="大厅活动页面" width="380"><br/><sub>活动</sub></td>
    <td><img src="docs/Assets/screenshots/6666.png" alt="捕鱼打斗页面" width="380"><br/><sub>捕鱼打斗页面</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/101010.png" alt="捕鱼打斗页面" width="380"><br/><sub>捕鱼打斗页面</sub></td>
    <td><img src="docs/Assets/screenshots/463643.png" alt="捕鱼打斗页面" width="380"><br/><sub>捕鱼打斗页面</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/99999.png" alt="捕鱼打斗页面" width="380"><br/><sub>捕鱼打斗页面</sub></td>
    <td><img src="docs/Assets/screenshots/1111111.png" alt="运营后台界面" width="380"><br/><sub>运营后台界面</sub></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/Assets/screenshots/3333.png" alt="捕鱼仓库" width="460"><br/><sub>捕鱼仓库</sub></td>
  </tr>
</table>

## 联系方式与商业合作


- Telegram：[@alibabama401](https://t.me/alibabama401)
- Email：<ttpoker40@gmail.com>
- GitHub：[@alibabamayun888](https://github.com/alibabamayun888)

---

## 许可与合规

本仓库开源部分代码以 [MIT License](LICENSE) 发布，可自由用于学习、研究与二次开发；完整商业工程见 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)。商业部署前请自行确认所在地区关于网络游戏版号、虚拟货币兑换、支付结算与未成年人防沉迷的合规要求。

---
