# OWC V4 发布仓库

OWC V4 是独立的 Rust 路由器后端，服务名 `owcd-v4`，API 前缀 `/api/v4`。

## 最新版本

- 版本：4.1.4
- 发布页：https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.1.4
- 签名清单：https://github.com/ethandong06-debug/owc-v4-dist/releases/latest/download/v4-manifest.json
- CDN 包：https://aka.doubaocdn.com/s/4FoC6q9uiZ
- CDN 清单：https://aka.doubaocdn.com/s/PiOgN7489w
- 飞书包：https://my.feishu.cn/file/V1ArbHhgDozSKBx6To6clesinPh
- 飞书清单：https://my.feishu.cn/file/F0KJbvF2uoqQCyxcHCgcGfsonIf

## 安装

```sh
curl -fL https://aka.doubaocdn.com/s/4FoC6q9uiZ -o owc-v4-4.1.4-arm64.tar.gz
tar -xzf owc-v4-4.1.4-arm64.tar.gz
cd owc-v4-4.1.4-arm64
./install.sh
```

安装后访问 `https://<路由器IP>:9443/health`，首次启动自动生成 TLS 自签证书。

## 版本选择

以 `releases/latest/download/v4-manifest.json` 为准。旧中间版本 `V4.1.2` 已标记为【已废弃】，不要与新版本混用；需要回滚时使用明确版本号并先核对签名清单。

## 发布

推送 `v4-release-request.json` 后，GitHub Actions 校验 Ed25519 签名、下载并校验包，然后创建 `V4.x.y` Release 并更新 `v4-manifest.json`。
