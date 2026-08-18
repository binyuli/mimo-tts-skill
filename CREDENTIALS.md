# MiMo TTS API Key 配置

## 获取 API Key

1. 访问 https://platform.xiaomimimo.com/console/api-keys
2. 使用小米账号登录
3. 创建新的 API Key

## 配置方式

编辑 `.env.mimo` 文件，填入你的 API Key：

```
MIMO_API_KEY=sk-xxxxxxxxxxxxxxxx
```

或 Token Plan Key：

```
MIMO_API_KEY=tp-xxxxxxxxxxxxxxxx
```

## Key 类型说明

| 前缀 | 类型 | 说明 |
|------|------|------|
| `sk-` | 按量付费 | 按实际使用量计费 |
| `tp-` | Token Plan | 固定订阅费，按套餐限量 |

## 安全提醒

`.env.mimo` 文件包含敏感信息，请勿分享或提交到公开仓库。
