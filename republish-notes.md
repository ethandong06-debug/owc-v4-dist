# OWC V4.1.4

- 版本：`4.1.4`
- 日期：2026-12-09
- 架构：arm64 静态二进制
- 包：`owc-v4-4.1.4-arm64.tar.gz`
- 大小：1,516,148 B
- SHA-256：`19e670ce6e4836261e66462f7decbfc48d1c950fb10e355a8e25aa8fd18e4095`
- 二进制 SHA-256：`435c4a035a92d78ced2875bc29206e1531d8e55c10b5e0b775998e535cd29380`
- 清单签名：`ghVAaIMCQEUcfMY3juNz7ODxSbpUdiohUgbwC7EP6wyUr3l29Jf9Pj4c+8Tis78qPx2I+xd2eRW2Xkh3D5W4DA==`

## 主要变化

- 自愈配置备份保留最近 5 份；新增备份列表与单份恢复。恢复前自动创建安全备份，只允许恢复 `dropbear`、`firewall`、`network`。
- dropbear 修复/恢复后延迟 2 秒后台重启，HTTP 响应不再等待；`network` 恢复返回 `reboot_required=true`，不现场切断远程通道。
- 策略白名单覆盖 `/etc/config/firewall` 的内部 zone：`lan`、`guest`、`owc_guest` 以及 network 含 `lan/guest` 的 zone；没有可用 zone 时回退 `lan`。
- 规则数在保存前预检 64 条上限，超限不写入 `policy.json`；`GET /api/v4/policy` 返回 `runtime.zones` 与 `runtime.rule_limit`。
- 审计同时读取 `events.jsonl` 与 4 MB 归档 `events.jsonl.1`，返回轮转元数据。
- 新增 `GET /api/v4/selfheal/backups`、`POST /api/v4/selfheal/restore`。

## 验证

- `cargo test --quiet`：49 passed / 0 failed。
- arm64 musl release 构建通过，无编译警告。
- VM 无 `/etc/config`、`wg`、ubus，真实路由器现场验收未做；访客 zone 依赖设备上已存在对应 firewall zone。

## 下载

- CDN：https://aka.doubaocdn.com/s/KPAbZnjwH3
- 清单：https://aka.doubaocdn.com/s/OJLWKFRJdJ
- 飞书：https://my.feishu.cn/file/Owmeb3MxOoMIYrxOreJcb8G6nHf
- 清单飞书：https://my.feishu.cn/file/UHHAbFvLHo95iYxfnOMcW4jhnqc
- GitHub Release：https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.4

