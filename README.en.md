<div align="center">

# Arcade Fishing City Source — Cocos2d-x + JS & Python Twisted Fishing Game + Admin Panel

**3 Independent Fishing Fields (1x / 30x / 300x) · 4 Classic Arcade Mini-Games · Full Lobby & Social Shop · Python Twisted + MySQL + 21x Redis Shards · Vue2 + EasyUI Admin**

[Live Docs Site](https://alibabamayun888.github.io/arcade-fishing-city-source/en/) · [Features](https://alibabamayun888.github.io/arcade-fishing-city-source/features.html) · [Architecture](https://alibabamayun888.github.io/arcade-fishing-city-source/architecture.html) · [Deployment](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html) · [FAQ](https://alibabamayun888.github.io/arcade-fishing-city-source/en/faq.html)

[![GitHub stars](https://img.shields.io/github/stars/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/network/members)
[![GitHub issues](https://img.shields.io/github/issues/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/issues)
[![License](https://img.shields.io/github/license/alibabamayun888/arcade-fishing-city-source?style=for-the-badge)](https://github.com/alibabamayun888/arcade-fishing-city-source/blob/main/LICENSE)
[![Site](https://img.shields.io/badge/site-online-0284c7?style=for-the-badge)](https://alibabamayun888.github.io/arcade-fishing-city-source/en/)

</div>

---

[简体中文](README.md) | [繁體中文](README.zh-TW.md) | English | [Documentation Site](https://alibabamayun888.github.io/arcade-fishing-city-source/en/)

**Arcade Fishing City Source** — An arcade-style fishing game city solution featuring **3 independent fishing fields**, **4 classic arcade mini-games**, a **full social lobby & economy**, and an **operations admin dashboard**. The client is built with **Cocos2d-x 3.16 + JavaScript (SpiderMonkey bindings)** and **Cocos Studio 2.1**, the server runs on **Python 2.7 / PyPy 2.5 (Twisted async)** with **MySQL 5.7 + 21-instance Redis sharding**, and the admin panel uses **Python + Twisted + Vue2 + EasyUI**.

Designed as a practical reference for **arcade fishing game architecture**, **Cocos2d-x + Twisted TCP/HTTP integration**, **real-time room synchronization**, and **game operations control panels**.

> **Open-source vs. Commercial Scope (Please Read)**
> Documentation and open-source slices in this repository are released under the [MIT License](LICENSE). The complete unencrypted commercial build (full client project, game server source, SQL schemas, and operations admin source) is licensed separately — see [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md).

---

## Live Documentation

| Page | Contents |
| --- | --- |
| [Home](https://alibabamayun888.github.io/arcade-fishing-city-source/en/) | Overview, key capabilities, screenshot gallery, FAQ |
| [Features](https://alibabamayun888.github.io/arcade-fishing-city-source/features.html) | 3 fishing fields, 4 mini-games, lobby systems & admin panel breakdown |
| [Architecture](https://alibabamayun888.github.io/arcade-fishing-city-source/architecture.html) | Client, HTTP/TCP gateway, Twisted server & 21-shard Redis design |
| [Deployment](https://alibabamayun888.github.io/arcade-fishing-city-source/deployment.html) | Environment requirements, Android NDK build & server checklist |
| [FAQ](https://alibabamayun888.github.io/arcade-fishing-city-source/en/faq.html) | Tech stack, build dependencies, balancing controls & licensing |

---

## System Architecture

![Arcade Fishing City System Architecture Diagram: Cocos2d-x 3.16+JS Client, HTTP/TCP Transport, Python Twisted Server, 21x Redis Sharding + MySQL 5.7, Vue2+EasyUI Admin Panel](docs/assets/img/architecture-flow.png)

---

## Feature Checklist

### 1. Core Fishing Gameplay (3 Independent Fields)

- **3 Fishing Fields**: **Novice Beach** (1x cannon), **Deep Sea Behemoth** (30x cannon), **Ghost Captain** (300x cannon)
- **Cannons & Skills**: Cannon upgrades, turret switching, multiplier selection; Freeze, Lock-on, Auto-fire, Nuke, Laser, and Horn items
- **Fish Waves & Bosses**: Scheduled fish schools, Boss encounters (Octopus Chef, Hammerhead Shark), fish tides, Golden Sharks, and Nian Beasts
- **Real-Time Multiplayer Tables**: Live settlement, diamond/item drops, onboarding quests, seat waiting, in-room chat & emotes

### 2. Classic Arcade Mini-Games (4 Games)

- **Grand Harvest (Fruit Slot Machine)**: 8 fruit betting lanes, progressive jackpot pool, reel animations & round history
- **Happy Clown**: Wheel spin & multiplier jackpot game
- **Red vs. Black War**: Classic card-battle betting with prize pool
- **Water Margin (Shui Hu Zhuan)**: Classic arcade line-betting machine

### 3. Full Lobby & Monetization Systems

- **Authentication**: Guest login, account login, and user agreement flow
- **Shop & Top-Up**: 7 coin tiers, 8 diamond tiers, 10x starter pack, Noble Monthly Card, VIP privileges
- **Reward Redemption**: Redeem game medals for phone top-up cards or gift cards
- **Quests & Check-In**: Daily check-in, monthly calendar, novice quests, daily missions, growth quests
- **Leaderboards & Inventory**: Wealth / Experience / Charm rankings; item bag, skill purchase & gifting
- **Social & Events**: Friends list, friend requests, one-click likes, invite rewards, red packets, announcements & marquee

### 4. Operations Admin Panel (Vue2 + EasyUI)

- **Live Dashboard**: Online players, registered users, daily sign-ups, total coins/diamonds, recharge count & revenue, platform net win/loss (refreshes every 15s)
- **User & Balance Management**: Player search and **manual coin/diamond balance adjustment** for QA and testing
- **Retention & Payment Analytics**: D1 / D3 / D7 / D15 retention tracking and per-order payment logs
- **Fish & Room Parameters**: Live tuning of fish HP, payout multipliers, and field configuration
- **Per-Player Win/Loss Balancing**: Configurable `win` / `lose` mode and duration per player for dynamic hit-rate testing and balance tuning
- **Security & Ops**: Admin RBAC permissions, full audit logs, runtime logs, and `hotfix` live patching (`webmgr`)

---

## Tech Stack

| Layer | Technology | Notes |
| --- | --- | --- |
| Client | Cocos2d-x 3.16 + JavaScript (SpiderMonkey), Cocos Studio 2.1 (`.csb`) | Cross-platform 2D rendering and UI layouts |
| Server | Python 2.7 (PyPy 2.5 recommended) + Twisted | Asynchronous event-driven game loop and room server |
| Storage | Redis (21-instance sharding) + MySQL 5.7 | Sharded in-memory seats/rankings + relational billing/accounts |
| Transport | HTTP (login / gateway) + Custom TCP Long-Connection (gameplay) | Low-latency real-time synchronization |
| Admin Panel | Python + Twisted + Vue2 + EasyUI | Operations dashboard, retention analytics & hotfix |
| Mobile Build | Android NDK r10e + Apache Ant + JDK 8 | Native Android build toolchain |

---

## 📱 Product Screenshots

<table>
  <tr>
    <td><img src="docs/Assets/screenshots/1111.png" alt="Arcade Fishing City main lobby with 3 fishing fields: Novice Beach 1x, Deep Sea Behemoth 30x, Ghost Captain 300x" width="380"><br/><sub>Main Lobby · 3 Independent Fishing Fields (1x / 30x / 300x)</sub></td>
    <td><img src="docs/Assets/screenshots/4444.png" alt="Arcade mini-game hall: Grand Harvest fruit machine, Happy Clown, Red vs Black, Water Margin" width="380"><br/><sub>Mini-Game Hall · 4 Classic Arcade Games</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/6666.png" alt="Deep-sea fishing battle with Golden Hammerhead Shark, Devil Ray, Swordfish and Lock/Freeze skills" width="380"><br/><sub>Fishing Combat · Bosses & Skill Combos</sub></td>
    <td><img src="docs/Assets/screenshots/99999.png" alt="Arcade fishing Boss encounter: Octopus Chef Boss, Whale Shark and Golden Shark" width="380"><br/><sub>Boss Encounter · Octopus Chef & Whale Shark</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/88888.png" alt="Multiplayer fishing table with novice cannon upgrade quest, laser and auto-fire" width="380"><br/><sub>Multiplayer Table · Cannon Upgrade & Quests</sub></td>
    <td><img src="docs/Assets/screenshots/101010.png" alt="Fish tide formation and mermaid guide for diamond drops and cannon unlock" width="380"><br/><sub>Fish Tide · Formation & Onboarding Guide</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/463643.png" alt="New player firing tutorial and sidebar for cannon switching, fish encyclopedia and settings" width="380"><br/><sub>Tutorial · Cannon Switch & Encyclopedia</sub></td>
    <td><img src="docs/Assets/screenshots/2222.png" alt="Events center: invite rewards, daily quests, red packets and growth packs" width="380"><br/><sub>Events Center · Invites, Quests & Red Packets</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/3333.png" alt="Inventory bag with Lock-on, Freeze, Berserk, Nuke and Horn skill items" width="380"><br/><sub>Inventory · Skill Items & Player Gifting</sub></td>
    <td><img src="docs/Assets/screenshots/5555.png" alt="Noble Monthly Card VIP perks dialog with daily coins, diamonds and exclusive cannon" width="380"><br/><sub>Noble Monthly Card · VIP Cannon & Daily Perks</sub></td>
  </tr>
  <tr>
    <td><img src="docs/Assets/screenshots/7777.png" alt="Starter 10x value recharge bundle dialog" width="380"><br/><sub>Starter Bundle · 10x Reward Pack</sub></td>
    <td><img src="docs/Assets/screenshots/1111111.png" alt="Operations Admin Dashboard showing online users, total coins/diamonds, retention and win/loss control" width="380"><br/><sub>Admin Panel · Live Metrics & Tuning</sub></td>
  </tr>
</table>

---

## Contact & Commercial Licensing

- Telegram: [@alibabama401](https://t.me/alibabama401)
- Email: <ttpoker40@gmail.com>
- GitHub: [@alibabamayun888](https://github.com/alibabamayun888)

---

## License & Compliance

Open-source files and documentation in this repository are released under the [MIT License](LICENSE). For the full commercial project and deployment licensing, see [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md). Before any commercial deployment, ensure compliance with all applicable regional regulations regarding online gaming licensing, virtual currency rules, payment processing, and minor protection.
