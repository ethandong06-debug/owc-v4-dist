# OWC V4 发布仓库

OWC V4 是独立的 Rust 路由器后端，服务名 `owcd-v4`，API 前缀 `/api/v4`。

## 最新版本

- 版本：4.0.3
- 发布页：https://github.com/ethandong06-debug/owc-v4-dist/releases/tag/V4.0.3
- 签名清单：https://github.com/ethandong06-debug/owc-v4-dist/releases/latest/download/v4-manifest.json
- CDN 包：https://aka.doubaocdn.com/s/KCeOzJxTN9
- 飞书包：https://my.feishu.cn/file/Euz8bKNtSo33ahxuPUGcP45Lnye
- 飞书清单：https://my.feishu.cn/file/XpfpbNv8moVOZvxYGHncIcqqnRc

## 安装

```sh
curl -fL https://aka.doubaocdn.com/s/KCeOzJxTN9 -o owc-v4-4.0.3-arm64.tar.gz
tar -xzf owc-v4-4.0.3-arm64.tar.gz
cd owc-v4-4.0.3-arm64
./install.sh
```

安装后访问 `https://<路由器IP>:9443/health`，首次启动自动生成 TLS 自签证书。

## 发布

推送 `v4-release-request.json` 后，GitHub Actions 校验 Ed25519 签名、下载并校验包，然后创建 `V4.x.y` Release 并更新 `v4-manifest.json`。
