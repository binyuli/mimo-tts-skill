---
name: mimo-tts
description: 小米 MiMo 语音合成 (TTS) - 支持预置音色、音色设计、音色克隆、唱歌、方言等
---

# MiMo TTS - 小米语音合成

基于小米 MiMo-V2.5-TTS 系列模型的语音合成工具。

## Quick Reference

| 模式 | 模型 | 说明 |
|------|------|------|
| 预置音色 | `mimo-v2.5-tts` | 8种精品音色，支持唱歌 |
| 音色设计 | `mimo-v2.5-tts-voicedesign` | 通过文本描述自定义音色 |
| 音色克隆 | `mimo-v2.5-tts-voiceclone` | 基于音频样本复刻音色 |

## 快速使用

### 基础用法
```bash
python ~/.claude/skills/mimo-tts/mimo-tts.py "你好世界"
python ~/.claude/skills/mimo-tts/mimo-tts.py "你好世界" --voice 茉莉
```

### 带风格控制
```bash
python ~/.claude/skills/mimo-tts/mimo-tts.py "(开心)你好世界！"
python ~/.claude/skills/mimo-tts/mimo-tts.py "(东北话)哎呀妈呀！"
python ~/.claude/skills/mimo-tts/mimo-tts.py "(唱歌)歌词内容" --voice 苏打
```

### 音色设计
```bash
python ~/.claude/skills/mimo-tts/mimo-tts.py "你好" --mode design --design "沙哑沧桑的青年男性"
```

### 音色克隆
```bash
python ~/.claude/skills/mimo-tts/mimo-tts.py "你好" --mode clone --clone reference.wav
```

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

## 风格标签

在文本开头添加 `(风格)` 标签：

- **情绪**：开心/悲伤/愤怒/温柔/高冷/活泼/紧张/兴奋
- **方言**：东北话/四川话/粤语/台湾腔
- **角色**：孙悟空/林黛玉
- **唱歌**：唱歌/sing/singing
- **音频标签**：叹气/深呼吸/笑/大笑/哽咽/颤抖

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| text | 要合成的文本 | 必填 |
| --mode | default/design/clone | default |
| --voice | 预置音色名 | 冰糖 |
| --design | 音色描述 (design模式) | - |
| --clone | 参考音频路径 (clone模式) | - |
| --style | 自然语言风格控制 | - |
| --output, -o | 输出文件路径 | 自动生成 |
| --list-voices | 列出所有音色 | - |

## API Key 配置

1. 获取 API Key: https://platform.xiaomimimo.com/console/api-keys
2. 编辑 `~/.claude/skills/mimo-tts/.env.mimo`
3. 填入 API Key

支持两种 Key 类型：
- `sk-xxxxx`：按量付费
- `tp-xxxxx`：Token Plan 订阅

## Windows Notes

- 使用 `python`（不是 `python3`）
- 输出文件默认为 WAV 格式
