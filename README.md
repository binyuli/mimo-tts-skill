# MiMo TTS - 小米语音合成 Claude Code Skill

基于小米 MiMo-V2.5-TTS 系列模型的语音合成工具，支持 Claude Code 直接调用。

## ✨ 功能特性

- 🎤 **预置音色合成** - 8种精品音色开箱即用（冰糖、茉莉、苏打、白桦等）
- 🎨 **音色设计** - 通过文本描述自定义音色（如"沙哑沧桑的青年男性"）
- 🔊 **音色克隆** - 基于音频样本复刻任意音色
- 🎭 **风格控制** - 支持情绪、方言、角色扮演、唱歌等多种风格
- 🎵 **唱歌模式** - 支持中文歌词演唱

## 📦 安装

### 方式一：一键安装（推荐）

```bash
# 克隆项目到 Claude Code skills 目录
git clone https://github.com/binyuli/mimo-tts-skill.git ~/.claude/skills/mimo-tts

# 安装依赖
pip install openai

# 配置 API Key
cp ~/.claude/skills/mimo-tts/.env.example ~/.claude/skills/mimo-tts/.env.mimo
# 编辑 ~/.claude/skills/mimo-tts/.env.mimo，填入你的 API Key
```

### 方式二：手动安装

```bash
# 1. 克隆项目
git clone https://github.com/binyuli/mimo-tts-skill.git
cd mimo-tts-skill

# 2. 安装依赖
pip install openai

# 3. 配置 API Key
cp .env.example .env.mimo
# 编辑 .env.mimo 文件，填入你的 API Key

# 4. 复制到 Claude Code skills 目录
# macOS/Linux
cp -r . ~/.claude/skills/mimo-tts

# Windows (PowerShell)
Copy-Item -Recurse . $env:USERPROFILE\.claude\skills\mimo-tts
```

## 🚀 使用方法

### 命令行直接使用

```bash
# 基础用法 - 使用默认音色（冰糖）
python mimo-tts.py "你好世界"

# 指定音色
python mimo-tts.py "你好世界" --voice 茉莉

# 带风格控制
python mimo-tts.py "(开心)你好世界！"
python mimo-tts.py "(东北话)哎呀妈呀，这天儿也忒冷了！"

# 唱歌模式
python mimo-tts.py "(唱歌)原谅我这一生不羁放纵爱自由" --voice 苏打

# 指定输出文件
python mimo-tts.py "你好" -o output.wav
```

### 在 Claude Code 中使用

安装 Skill 后，可以直接在 Claude Code 中调用：

```
/mimo-tts 你好世界
/mimo-tts 你好世界 --voice 茉莉
/mimo-tts "(唱歌)歌词内容" --voice 苏打
/mimo-tts "文字内容" --mode design --design "音色描述"
/mimo-tts "文字内容" --mode clone --clone reference.wav
```

## 📋 支持的模型

| Model ID | 功能 | 说明 |
|----------|------|------|
| `mimo-v2.5-tts` | 预置音色合成 | 支持唱歌，不支持音色设计/克隆 |
| `mimo-v2.5-tts-voicedesign` | 音色设计 | 通过文本描述生成音色 |
| `mimo-v2.5-tts-voiceclone` | 音色克隆 | 基于音频样本复刻音色 |

## 🎤 预置音色

| 音色名 | Voice ID | 语言 | 性别 |
|--------|----------|------|------|
| 冰糖 | `冰糖` | 中文 | 女性 |
| 茉莉 | `茉莉` | 中文 | 女性 |
| 苏打 | `苏打` | 中文 | 男性 |
| 白桦 | `白桦` | 中文 | 男性 |
| Mia | `Mia` | 英文 | 女性 |
| Chloe | `Chloe` | 英文 | 女性 |
| Milo | `Milo` | 英文 | 男性 |
| Dean | `Dean` | 英文 | 男性 |

## 🎭 风格控制

### 标签控制（推荐）

在文本开头添加 `(风格)` 标签：

```bash
# 基础情绪
"(开心)你好！"
"(悲伤)再见了..."
"(愤怒)你怎么能这样！"

# 复合情绪
"(怅然)这么多年过去了..."
"(欣慰)终于完成了..."

# 整体语调
"(温柔)晚安..."
"(高冷)哦。"
"(活泼)早上好呀！"

# 方言
"(东北话)哎呀妈呀！"
"(四川话)要得嘛！"
"(粤语)唔该晒！"
"(台湾腔)真的假的！"

# 角色扮演
"(孙悟空)俺老孙来也！"
"(林黛玉)这花开得倒好..."

# 唱歌
"(唱歌)歌词内容"
```

### 自然语言控制

通过 `--style` 参数传入自然语言描述：

```bash
python mimo-tts.py "你好" --style "用轻快上扬的语调，语速稍快，带着激动"
```

### 音频标签控制

在文本中插入细粒度控制标签：

```bash
"(紧张，深呼吸)呼……冷静，冷静。(语速加快)加油，你可以的！"
"(颤抖)我...我真的不知道..."
"(大笑)哈哈哈，太好笑了！"
```

支持的音频标签：
- **语速与节奏**：吸气/深呼吸/叹气/喘息/屏息
- **情绪状态**：紧张/害怕/激动/疲惫/委屈/撒娇
- **语音特征**：颤抖/变调/破音/鼻音/气声/沙哑
- **哭笑表达**：笑/轻笑/大笑/冷笑/抽泣/呜咽/哽咽

## 🎨 音色设计

使用 `--mode design` 通过文本描述创建自定义音色：

```bash
python mimo-tts.py "你好世界" --mode design --design "一个沙哑沧桑的青年男性声音，像经历过很多故事"

python mimo-tts.py "晚安" --mode design --design "一个温柔甜美的年轻女性声音，带点慵懒"

python mimo-tts.py "紧急通知" --mode design --design "一个严肃权威的中年男性播音腔"
```

## 🔊 音色克隆

使用 `--mode clone` 基于参考音频克隆音色：

```bash
python mimo-tts.py "你好世界" --mode clone --clone /path/to/reference.wav
```

## 📁 项目结构

安装后的目录结构：

```
~/.claude/skills/mimo-tts/
├── SKILL.md           # Skill 说明文档
├── mimo-tts.py        # 主脚本
├── .env.mimo          # 你的 API Key（不要提交到 Git）
├── .env.example       # 环境变量示例
├── CREDENTIALS.md     # 凭证说明
└── .gitignore         # Git 忽略规则
```

## ⚠️ 注意事项

1. **API Key 安全**：`.env.mimo` 文件包含你的 API Key，已添加到 `.gitignore`，请勿提交到 Git
2. **Token Plan 用户**：如果你的 API Key 以 `tp-` 开头，脚本会自动使用 Token Plan 的 URL
3. **流式调用**：如需流式输出，音频格式请指定为 `pcm16`

## 🔗 相关链接

- [Xiaomi MiMo 开放平台](https://platform.xiaomimimo.com)
- [MiMo API 文档](https://mimo.mi.com/docs/welcome)
- [获取 API Key](https://platform.xiaomimimo.com/console/api-keys)

## 📄 License

MIT License
