# OWC V4 发布仓库

OWC V4 是独立的 Rust 路由器后端，服务名 `owcd-v4`，API 前缀 `/api/v4`。本仓库只放已签名、可校验的发布包与清单；源码在私有仓库 [`owc-v4`](https://github.com/ethandong06-debug/owc-v4)。

## 最新版本

- 版本：`4.1.8`
- 发布页：https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.8
- 源码快照：https://github.com/ethandong06-debug/owc-v4/tree/V4.1.8
- 签名清单：https://github.com/ethandong06-debug/owc-v4-dist/releases/latest/download/v4-manifest.json
- CDN 包：https://aka.doubaocdn.com/s/uVVOQJQMxI
- CDN 清单：https://aka.doubaocdn.com/s/RQEhNN1r7D
- 飞书包：https://my.feishu.cn/file/VTnkblpyaoV7iMxPjT5c1tWNnDb
- 飞书清单：https://my.feishu.cn/file/P0zLbX1cRocET8xk7Tcchwqzn4d
- SHA-256：`b7675f1e4cf2ab6fbdf746eb321874387e8fe67f7755efa2747be8ec4d30b96f`
- 大小：1,555,773 B

## 安装

```sh
curl -fL https://aka.doubaocdn.com/s/uVVOQJQMxI -o owc-v4-4.1.8-arm64.tar.gz
tar -xzf owc-v4-4.1.8-arm64.tar.gz
cd owc-v4-4.1.8-arm64
./install.sh
```

安装后访问 `https://<路由器IP>:9443/health`，首次启动自动生成 TLS 自签证书。旧配置不迁移，V4 为 clean-room 重做。

## 全部版本

| 版本 | 日期 | 摘要 | 发布页 |
|---|---|---|---|
| `4.1.8` | 2026-12-11 | 修复 inventory 匿名段/VLAN 识别、任务取消注册窗口、STALE 邻居覆盖在线状态 | [V4.1.8](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.8) |
| `4.1.7` | 2026-12-11 | 设备 conntrack 流量与 `/devices/traffic`、`network/inventory`、任务取消 abort、WireGuard/WiFi 密钥脱敏、ARP 设备兜底 | [V4.1.7](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.7) |
| `4.1.6` | 2026-12-10 | 停止/卸载修复：事件监听可取消、WireGuard 对称拆除、卸载确认进程死亡、安装前基线 | [V4.1.6](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.6) |
| `4.1.4` | 2026-12-09 | 自愈备份保留 5 份并支持恢复、白名单覆盖访客 zone、64 条规则预检、审计归档 | [V4.1.4](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.4) |
| `4.1.3` | 2026-12-09 | 白名单真正下发：允许设备 ACCEPT + 默认 REJECT，空名单拒绝开启 | [V4.1.3](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.3) |
| `4.1.2` | 2026-12-09 | WireGuard 一键隧道闭环、审计 items、LAN DHCP/WAN 速率/DDNS 状态、自愈收紧 WAN | [V4.1.2](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.2) |
| `4.1.1` | 2026-12-09 | 补更新源连通性测试 API，逐源返回 role/url/ok/version/latency_ms/message | [V4.1.1](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.1) |
| `4.1.0` | 2026-12-09 | App 客户端 V4 全量接入、策略持久化、访客网络、安全审计/自愈、命令、分钟级历史 | [V4.1.0](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.0) |
| `4.0.7` | 2026-12-09 | 策略清空、WireGuard peer 重命名、空配置备份恢复、DDNS 密码字段识别、事件落盘 | [V4.0.7](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.7) |
| `4.0.6` | 2026-12-09 | 事件 ID 单调、SSE Last-Event-ID 重放、inotify 文件监听、领域事件补全 | [V4.0.6](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.6) |
| `4.0.5` | 2026-12-09 | 配置事务快照权限 `0600`；继承 4.0.4 的请求限长、事务恢复、OTA 防降级 | [V4.0.5](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.5) |
| `4.0.4` | 2026-12-09 | 请求体流式限长、URL token 收紧、事务持久化、OTA 防降级、WireGuard 恢复、备份安全快照 | [V4.0.4](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.4) |
| `4.0.3` | 2026-12-09 | 默认端口改 `9443/8089`、版本编译期注入、endpoint 校验、备份 `0600` | [V4.0.3](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.3) |
| `4.0.2` | 2026-12-08 | 默认 `9443/8089`、endpoint 校验、备份 `0600`、版本编译期注入 | [V4.0.2](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.2) |
| `4.0.1` | 2026-12-08 | 首个可安装 V4 包：事件驱动、TLS/SSE、配置事务、WireGuard/DDNS/策略、诊断/备份/OTA | [V4.0.1](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.1) |
| `4.0.0` | 2026-12-08 | 首个 Rust 独立后端骨架 | [V4.0.0](https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.0) |

## 版本选择

以 `releases/latest/download/v4-manifest.json` 为准。`V4.1.2` 已标记为【已废弃】，不要与新版本混用；需要回滚时使用明确版本号并先核对签名清单。

## 发布

推送 `v4-release-request.json` 后，GitHub Actions 校验 Ed25519 签名、下载并校验包，然后创建 `V4.x.y` Release 并更新 `v4-manifest.json`。
