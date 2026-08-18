#!/usr/bin/env python3
"""
MiMo TTS - 小米语音合成工具
支持三种模式：
1. 预置音色合成 (default)
2. 文本描述设计音色 (design)
3. 音频样本克隆音色 (clone)
"""

import os
import sys
import base64
import argparse
from datetime import datetime
from openai import OpenAI


def load_env_file():
    """从 .env.mimo 文件加载环境变量"""
    env_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env.mimo")
    if os.path.exists(env_file):
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    os.environ.setdefault(key.strip(), value.strip())


def get_client():
    """获取 MiMo API 客户端"""
    load_env_file()  # 先加载 .env.mimo 文件
    api_key = os.environ.get("MIMO_API_KEY")
    if not api_key or api_key == "你的Key粘贴到这里":
        print("错误: 请在 .env.mimo 文件中设置 MIMO_API_KEY")
        print(f"文件位置: {os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env.mimo')}")
        print("获取方式: https://platform.xiaomimimo.com/console/api-keys")
        sys.exit(1)

    # 根据 Key 类型选择 URL
    if api_key.startswith("tp-"):
        base_url = "https://token-plan-cn.xiaomimimo.com/v1"  # Token Plan
    else:
        base_url = "https://api.xiaomimimo.com/v1"  # 按量付费

    return OpenAI(
        api_key=api_key,
        base_url=base_url
    )


def tts_default(client, text, voice="冰糖", style="", output=None):
    """预置音色合成"""
    messages = []
    if style:
        messages.append({"role": "user", "content": style})
    else:
        messages.append({"role": "user", "content": ""})
    messages.append({"role": "assistant", "content": text})

    completion = client.chat.completions.create(
        model="mimo-v2.5-tts",
        messages=messages,
        audio={"format": "wav", "voice": voice}
    )

    return completion


def tts_voicedesign(client, text, description, output=None):
    """文本描述设计音色"""
    messages = [
        {"role": "user", "content": description},
        {"role": "assistant", "content": text}
    ]

    completion = client.chat.completions.create(
        model="mimo-v2.5-tts-voicedesign",
        messages=messages,
        audio={"format": "wav"}
    )

    return completion


def tts_voiceclone(client, text, reference_audio, style="", output=None):
    """音频样本克隆音色"""
    # 读取参考音频
    with open(reference_audio, "rb") as f:
        audio_data = base64.b64encode(f.read()).decode("utf-8")

    messages = []
    if style:
        messages.append({"role": "user", "content": style})
    else:
        messages.append({"role": "user", "content": ""})
    messages.append({"role": "assistant", "content": text})

    completion = client.chat.completions.create(
        model="mimo-v2.5-tts-voiceclone",
        messages=messages,
        audio={
            "format": "wav",
            "reference_audio": audio_data
        }
    )

    return completion


def save_audio(completion, output):
    """保存音频文件"""
    message = completion.choices[0].message
    audio_bytes = base64.b64decode(message.audio.data)

    with open(output, "wb") as f:
        f.write(audio_bytes)

    return output


def main():
    parser = argparse.ArgumentParser(description="MiMo TTS 语音合成工具")
    parser.add_argument("text", help="要合成的文本")
    parser.add_argument("--mode", choices=["default", "design", "clone"],
                        default="default", help="合成模式 (default: 预置音色, design: 音色设计, clone: 音色克隆)")
    parser.add_argument("--voice", default="冰糖",
                        help="预置音色名称 (冰糖/茉莉/苏打/白桦/Mia/Chloe/Milo/Dean)")
    parser.add_argument("--design", help="音色描述文本 (仅 design 模式)")
    parser.add_argument("--clone", help="参考音频文件路径 (仅 clone 模式)")
    parser.add_argument("--style", default="", help="风格控制指令")
    parser.add_argument("--output", "-o", help="输出文件路径")
    parser.add_argument("--list-voices", action="store_true", help="列出所有预置音色")

    args = parser.parse_args()

    # 列出音色
    if args.list_voices:
        print("预置音色列表:")
        print("=" * 50)
        voices = [
            ("冰糖", "中文", "女性"),
            ("茉莉", "中文", "女性"),
            ("苏打", "中文", "男性"),
            ("白桦", "中文", "男性"),
            ("Mia", "英文", "女性"),
            ("Chloe", "英文", "女性"),
            ("Milo", "英文", "男性"),
            ("Dean", "英文", "男性"),
        ]
        for name, lang, gender in voices:
            print(f"  {name:10} | {lang} | {gender}")
        return

    # 生成输出文件名
    if not args.output:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        args.output = f"mimo_tts_{timestamp}.wav"

    # 获取客户端
    client = get_client()

    # 根据模式调用
    print(f"模式: {args.mode}")
    print(f"文本: {args.text[:50]}{'...' if len(args.text) > 50 else ''}")

    try:
        if args.mode == "default":
            print(f"音色: {args.voice}")
            completion = tts_default(client, args.text, args.voice, args.style)

        elif args.mode == "design":
            if not args.design:
                print("错误: design 模式需要 --design 参数指定音色描述")
                sys.exit(1)
            print(f"音色描述: {args.design[:50]}...")
            completion = tts_voicedesign(client, args.text, args.design)

        elif args.mode == "clone":
            if not args.clone:
                print("错误: clone 模式需要 --clone 参数指定参考音频")
                sys.exit(1)
            if not os.path.exists(args.clone):
                print(f"错误: 参考音频文件不存在: {args.clone}")
                sys.exit(1)
            print(f"参考音频: {args.clone}")
            completion = tts_voiceclone(client, args.text, args.clone, args.style)

        # 保存音频
        output_path = save_audio(completion, args.output)
        print(f"\n[OK] 音频已保存到: {output_path}")

    except Exception as e:
        print(f"\n[ERROR] 调用失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
