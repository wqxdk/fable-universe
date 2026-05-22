"""
update_world.py
用法：把 AI 输出的完整回复粘贴到 output.txt，然后运行：
    python scripts/update_world.py

脚本会自动：
1. 从 output.txt 里提取 ---FABLE_UPDATE--- 块
2. 把它追加到 fable_world.md
3. 提示你手动把故事存到 stories/ 文件夹
"""

import re
from pathlib import Path

OUTPUT_FILE = Path("output.txt")
WORLD_FILE  = Path("fable_world.md")

def extract_update_block(text):
    pattern = r"---FABLE_UPDATE---(.*?)---END_UPDATE---"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(0).strip()
    return None

def get_story_number(block):
    match = re.search(r"故事编号[：:]\s*(F-\d+)", block)
    return match.group(1) if match else "未知编号"

def main():
    if not OUTPUT_FILE.exists():
        print("❌ 找不到 output.txt，请先把 AI 的输出粘贴到这个文件里")
        return

    text = OUTPUT_FILE.read_text(encoding="utf-8")
    block = extract_update_block(text)

    if not block:
        print("❌ 未找到更新块，请确认 AI 输出里包含 ---FABLE_UPDATE--- 格式")
        return

    story_num = get_story_number(block)

    # 追加到 fable_world.md
    with open(WORLD_FILE, "a", encoding="utf-8") as f:
        f.write(f"\n\n{block}\n")

    print(f"✅ {story_num} 的档案更新已写入 fable_world.md")
    print(f"📝 请手动把故事正文存到 stories/{story_num}.md")
    print(f"📋 请在 concepts/_index.md 里添加一行记录")

    # 清空 output.txt 等待下一次
    OUTPUT_FILE.write_text("", encoding="utf-8")
    print("🧹 output.txt 已清空，等待下次使用")

if __name__ == "__main__":
    main()
