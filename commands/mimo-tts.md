---
description: 小米 MiMo 语音合成 (TTS) - 支持预置音色、音色设计、音色克隆
---

# MiMo 语音合成

使用小米 MiMo-V2.5-TTS 系列模型进行语音合成。

## 使用方式

### 1. 预置音色合成（默认）
```
/mimo-tts 要合成的文字
/mimo-tts 要合成的文字 --voice 茉莉
/mimo-tts "(唱歌)歌词内容"
```

### 2. 文本描述设计音色
```
/mimo-tts 要合成的文字 --mode design --design "一个温柔的年轻女性声音"
```

### 3. 音频样本克隆音色
```
/mimo-tts 要合成的文字 --mode clone --clone /path/to/reference.wav
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| text | 要合成的文本 | 必填 |
| --mode | 模式: default/design/clone | default |
| --voice | 预置音色名 | 冰糖 |
| --design | 音色描述 (design模式必填) | - |
| --clone | 参考音频路径 (clone模式必填) | - |
| --style | 风格控制指令 | - |
| --output, -o | 输出文件路径 | 自动生成 |
| --list-voices | 列出所有预置音色 | - |

## 预置音色

| 音色名 | 语言 | 性别 |
|--------|------|------|
| 冰糖 | 中文 | 女性 |
| 茉莉 | 中文 | 女性 |
| 苏打 | 中文 | 男性 |
| 白桦 | 中文 | 男性 |
| Mia | 英文 | 女性 |
| Chloe | 英文 | 女性 |
| Milo | 英文 | 男性 |
| Dean | 英文 | 男性 |

## 风格控制

### 标签控制（直接在文本中）
```
/mimo-tts "(开心)你好世界！"
/mimo-tts "(东北话)哎呀妈呀，这天儿也忒冷了！"
/mimo-tts "(磁性)夜已经深了，城市还在呼吸。"
/mimo-tts "(唱歌)歌词内容"
```

### 自然语言控制
```
/mimo-tts "你好世界" --style "用轻快上扬的语调，语速稍快，带着激动"
```

## API Key 配置

脚本会自动从 `.env.mimo` 文件读取 API Key，无需设置系统环境变量。

**配置步骤：**
1. 获取 API Key: https://platform.xiaomimimo.com/console/api-keys
2. 复制 `.env.example` 为 `.env.mimo`
3. 将 `.env.mimo` 中的占位符替换为真实的 API Key

**换 Key 时：** 只需修改 `.env.mimo` 文件即可，无需重启终端。

## 执行步骤

1. 调用 `python mimo-tts.py` 脚本（自动读取 .env.mimo）
2. 返回生成的音频文件路径

运行命令：
```bash
python mimo-tts.py "$ARGUMENTS"
```
