<div align="center">

# 電玩城捕魚源碼 | 街機捕魚合集與營運後台 | Cocos2d-x + JS + Python Twisted

**3 大獨立魚場（1 倍 / 30 倍 / 300 倍砲）· 4 款經典街機小遊戲 · 完整大廳社交商城 · Python / Twisted + MySQL + 21 分片 Redis · Vue2 + EasyUI 營運後台**

[線上文件站](https://alibabamayun888.github.io/arcade-fishing-city-source/zh-tw/) · [功能與能力](https://alibabamayun888.github.io/arcade-fishing-city-source/features.html) · [架構與目錄](https://alibabamayun888.github.io/arcade-fishing-city-source/architecture.html) · [部署與建置](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html) · [常見問題](https://alibabamayun888.github.io/arcade-fishing-city-source/zh-tw/faq.html)

[![GitHub stars](https://img.shields.io/github/stars/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/network/members)
[![GitHub issues](https://img.shields.io/github/issues/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/issues)
[![License](https://img.shields.io/github/license/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/blob/main/LICENSE)
[![Site](https://img.shields.io/badge/site-online-0284c7?style=for-the-badge)](https://alibabamayun888.github.io/arcade-fishing-city-source/zh-tw/)

</div>

---

[简体中文](README.md) | 繁體中文 | [English](README.en.md) | [專案主頁](https://alibabamayun888.github.io/arcade-fishing-city-source/zh-tw/)

**電玩城捕魚（Arcade Fishing City）** — 一套電玩城模式的街機捕魚遊戲工程與技術資料，包含 **3 個獨立魚場**、**4 款經典街機小遊戲**、**完整大廳系統**與 **Vue2 + EasyUI 營運後台**。客戶端採用 **Cocos2d-x 3.16 + JavaScript（SpiderMonkey 綁定）** 與 **Cocos Studio 2.1**，服務端採用 **Python 2.7 / PyPy 2.5（Twisted 非同步框架）+ MySQL 5.7 + Redis（21 實例分片）**，營運後台採用 **Python + Twisted + Vue2 + EasyUI**。

適合作為**電玩城捕魚遊戲架構參考**、**Cocos2d-x + Python Twisted 聯調研究**、**捕魚數值與後台風控設計**與**二次開發起點**。

> **開源與商業版本說明（請先閱讀）**
> 本倉庫文件與開源部分以 [MIT License](LICENSE) 發布；完整未加密可部署商業工程（含全部客戶端工程、服務端業務源碼、資料庫腳本與營運後台源碼）透過商業授權單獨提供，詳見 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)。

---

## 線上文件

| 頁面 | 內容 |
| --- | --- |
| [首頁](https://alibabamayun888.github.io/arcade-fishing-city-source/zh-tw/) | 專案總覽、核心特性、產品截圖預覽、常見問題 |
| [功能與能力](https://alibabamayun888.github.io/arcade-fishing-city-source/features.html) | 3 大魚場、4 款街機小遊戲、大廳系統與營運後台逐項拆解 |
| [架構與目錄](https://alibabamayun888.github.io/arcade-fishing-city-source/architecture.html) | 客戶端、HTTP/TCP 閘道、Twisted 服務端與 21 分片 Redis 架構 |
| [部署與建置](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html) | 執行環境需求、Android NDK 編譯、服務端與後台部署清單 |
| [常見問題](https://alibabamayun888.github.io/arcade-fishing-city-source/zh-tw/faq.html) | 技術選型、部署相依、數值平衡、開源範圍與商業授權 |

---

## 系統架構圖

![電玩城捕魚系統技術架構圖：Cocos2d-x 3.16+JS 客戶端、HTTP/TCP 通訊協議層、Python Twisted 服務端、21 實例 Redis 分片與 MySQL 5.7、Vue2+EasyUI 營運後台](docs/assets/img/architecture-flow.png)

---

## 電玩城捕魚功能清單

### 1. 捕魚核心玩法（3 大獨立魚場）

- **三大獨立漁場**：**新手海灘**（1 倍砲）、**深海巨獸**（30 倍砲）、**幽靈船長**（300 倍砲）
- **砲台與技能系統**：砲台升級、換砲、倍率切換；冰凍、鎖定、自動開砲、核彈、雷射、號角等技能道具
- **豐富魚種與事件**：常規魚群刷新、海盜廚師 / 章魚 BOSS、魚潮陣型、黃金鯊、年獸等特殊魚
- **多人即時同桌**：即時結算、隨機掉落鑽石 / 道具、新手引導與任務推進、席位等待、聊天與表情

### 2. 街機小遊戲（4 款）

- **經典大豐收（水果機）**：8 種水果押注、彩池累積、開獎動畫與歷史紀錄
- **歡樂小丑**：轉盤抽獎與獎池倍增玩法
- **紅黑大戰**：紅黑對抗押注、即時獎池開獎
- **水滸傳**：水滸主題經典連線街機押注

### 3. 完整大廳與商業化系統

- **帳號與登入**：遊客登入 / 帳號登入 / 使用者協議
- **商城與儲值**：買金幣（7 檔）、買鑽石（8 檔）、首儲小額 10 倍回饋、貴族月卡、VIP 特權
- **兌獎商城**：支援話費卡、京東卡等實體 / 卡密透過捕魚勳章兌換
- **任務與簽到**：每日簽到、本月簽到日曆、新手任務、每日任務、成長任務
- **排行榜與倉庫**：財富榜 / 經驗榜 / 魅力榜；倉庫道具管理、技能購買與好友贈送
- **社交與活動中心**：好友列表 / 申請 / 訊息、一鍵按讚、邀請獎勵、土豪發紅包、成長大禮包、聊天、跑馬燈與全服公告

### 4. 營運後台（Vue2 + EasyUI）

- **數據概覽看板**：當前在線、註冊用戶、今日新增、金幣/鑽石總量、儲值筆數與總額、平台總輸贏（每 15 秒更新）
- **用戶與資產管理**：玩家列表、精準搜尋、**資產調整（金幣 / 鑽石測試發放）**
- **留存與付費分析**：次日 / 3 日 / 7 日 / 15 日留存率統計，每筆儲值明細與總額對帳
- **漁場與魚兒參數**：線上調節魚種血量、倍率與漁場狀態
- **輸贏控制調節**：支援單玩家 `win` / `lose` 模式 + 生效時長設定，動態調整命中率（用於測試與數值平衡）
- **安全與維運**：管理員權限管理、全量操作日誌留痕、設定管理、執行日誌與 `hotfix` 熱更（原 `webmgr`）

---

## 技術棧

| 層 | 技術選型 | 說明 |
| --- | --- | --- |
| 客戶端 | Cocos2d-x 3.16 + JavaScript（SpiderMonkey 綁定）、Cocos Studio 2.1（`.csb` 介面） | 跨平台 2D 街機渲染與熱更介面配置 |
| 服務端 | Python 2.7（推薦 PyPy 2.5）+ Twisted 非同步框架 | 高併發非同步網路迴圈與房間狀態管理 |
| 儲存與快取 | Redis（21 個實例分片）+ MySQL 5.7 | 分片承擔即時席位/排行/快取，MySQL 持久化流水與帳號 |
| 通訊協議 | HTTP（登入 / 閘道 / 公告）+ 自訂 TCP 長連線（即時捕魚 / 小遊戲） | 弱網重連與低延遲同步 |
| 營運後台 | Python + Twisted + Vue2 + EasyUI | 數據看板、留存分析、魚兒參數與熱更管理 |
| 客戶端建置 | Android NDK r10e + Apache Ant + JDK 8 | Android APK 編譯打包工具鏈 |

---

## 📱 產品截圖預覽

<table>
  <tr>
    <td><img src="docs/Assets/screenshots/1111.png" alt="電玩城捕魚漁場選擇主大廳：新手海灘1倍砲、深海巨獸30倍砲、幽靈船長300倍砲" width="380"><br/><sub>遊戲主大廳 · 三大獨立魚場（1x / 30x / 300x）</sub></td>
    <td><img src="docs/Assets/screenshots/4444.png" alt="電玩城捕魚街機小遊戲廳：經典大豐收水果機、歡樂小丑、紅黑大戰、水滸傳" width="380"><br/><sub>街機遊戲廳 · 4 款經典小遊戲</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/6666.png" alt="深海捕魚即時對戰介面：黃金錘頭鯊、魔鬼魚、劍魚與冰凍鎖定技能" width="380"><br/><sub>捕魚戰鬥 · 黃金錘頭鯊與技能連擊</sub></td>
    <td><img src="docs/Assets/screenshots/99999.png" alt="電玩城捕魚BOSS實戰場景：章魚廚師BOSS、鯨鯊與黃金鯊" width="380"><br/><sub>BOSS 出場 · 章魚廚師與鯨鯊魚潮</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/88888.png" alt="多人同桌捕魚場景：新手任務升級砲台、雷射與自動開砲功能" width="380"><br/><sub>多人同桌 · 新手任務與砲台升級</sub></td>
    <td><img src="docs/Assets/screenshots/101010.png" alt="捕魚魚潮陣型與美人魚小汐鑽石掉落引導" width="380"><br/><sub>魚潮陣型 · 鑽石掉落與砲台解鎖引導</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/463643.png" alt="捕魚新手開砲教學與換砲圖鑑設定側邊欄" width="380"><br/><sub>新手教學 · 換砲 / 圖鑑 / 連續開火</sub></td>
    <td><img src="docs/Assets/screenshots/2222.png" alt="電玩城捕魚精彩活動中心：邀請獎勵、每日任務、土豪發紅包、成長大禮包" width="380"><br/><sub>活動中心 · 邀請獎勵 / 紅包 / 禮包</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/3333.png" alt="捕魚背包倉庫介面：鎖定、冰凍、狂暴、核彈、號角道具購買與贈送" width="380"><br/><sub>背包倉庫 · 技能道具與好友贈送</sub></td>
    <td><img src="docs/Assets/screenshots/5555.png" alt="電玩城捕魚貴族月卡特權彈窗：每日金幣鑽石、自動開砲與VIP專屬砲台" width="380"><br/><sub>貴族月卡 · VIP 專屬砲台與每日特權</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/7777.png" alt="電玩城捕魚首儲10倍回饋大禮包介面" width="380"><br/><sub>首儲禮包 · 10 倍回饋道具組合</sub></td>
    <td><img src="docs/Assets/screenshots/1111111.png" alt="捕魚電玩城營運後台數據概覽：在線人數、註冊用戶、金幣鑽石總量、留存與輸贏控制" width="380"><br/><sub>營運後台 · 數據概覽與數值風控</sub></td>
  </tr>
</table>

---

## 聯絡方式與商業合作

- Telegram：[@alibabama401](https://t.me/alibabama401)
- Email：<ttpoker40@gmail.com>
- GitHub：[@alibabamayun888](https://github.com/alibabamayun888)

---

## 授權與合規

本倉庫開源部分程式碼與文件以 [MIT License](LICENSE) 發布，可自由用於學習、研究與二次開發；完整商業工程見 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)。商業部署前請自行確認所在地區關於網路遊戲版號、虛擬貨幣兌換、支付結算與未成年人防沉迷的合規要求。
