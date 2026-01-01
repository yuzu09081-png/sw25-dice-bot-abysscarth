import discord
from discord import app_commands
import os
import random

# --- 設定 ---
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# --- データテーブル集約 ---

# 1. アビスカース表 (2-P284)
ABYSS_EFFECTS = {
    "1": {"1": "自傷の", "2": "嘆きの", "3": "優しき", "4": "差別の", "5": "脆弱な", "6": "無謀な"},
    "2": {"1": "重い", "2": "難しい", "3": "軟弱な", "4": "病弱な", "5": "過敏な", "6": "陽気な"},
    "3": {"1": "たどたどしい", "2": "代弁する", "3": "施しは受けない", "4": "死に近い", "5": "おしゃれな", "6": "マナを吸う"},
    "4": {"1": "鈍重な", "2": "定まらない", "3": "錯乱の", "4": "足絡みの", "5": "滑り落ちる", "6": "悪臭放つ"},
    "5": {"1": "醜悪な", "2": "唸る", "3": "ふやけた", "4": "古傷の", "5": "まばゆい", "6": "栄光なき"},
    "6": {"1": "正直者の", "2": "乗り物酔いの", "3": "碧を厭う", "4": "我慢できない", "5": "つきまとう", "6": "のろまな"}
}

# 2. アビスカース分類決定表 (2-P286)
ABYSS_CATEGORY = {
    "1": {"1": "蛮族", "2": "動物", "3": "植物", "4": "アンデッド", "5": "魔法生物", "6": "蛮族、動物、植物、アンデッド、魔法生物から任意"},
    "2": {"1": "魔動機", "2": "幻獣", "3": "妖精", "4": "魔神", "5": "人族", "6": "魔動機、幻獣、妖精、魔神、人族から任意"}
}

# 3. アビスカース属性決定表 (2-P286)
ABYSS_ATTRIBUTE = {
    "1": {"1": "土", "2": "水・氷", "3": "炎", "4": "風", "5": "雷", "6": "純エネルギー"},
    "2": {"1": "断空", "2": "衝撃", "3": "毒", "4": "病気", "5": "呪い", "6": "精神効果"}
}

@client.event
async def on_ready():
    await tree.sync()
    print(f'ログイン完了: {client.user.name}')

# --- コマンド実行関数 ---

@tree.command(name="abysscarth", description="アビスカース表を振るよ(2-P284)")
async def abysscarth(interaction: discord.Interaction):
    d1, d2 = str(random.randint(1, 6)), str(random.randint(1, 6))
    name = ABYSS_EFFECTS.get(d1, {}).get(d2, "不明")
    await interaction.response.send_message(f"🎲 **アビスカース表**: {d1}-{d2} ({name})")

@tree.command(name="kabysscarth2", description="アビスカース分類決定表を振るよ(2-P286)")
async def kabysscarth2(interaction: discord.Interaction):
    d1, d2 = str(random.randint(1, 2)), str(random.randint(1, 6))
    name = ABYSS_CATEGORY.get(d1, {}).get(d2, "不明")
    await interaction.response.send_message(f"🎲 **分類決定表**: {d1}-{d2} ({name})")

@tree.command(name="kabysscarth3", description="アビスカース属性決定表を振るよ(2-P286)")
async def kabysscarth3(interaction: discord.Interaction):
    d1, d2 = str(random.randint(1, 2)), str(random.randint(1, 6))
    name = ABYSS_ATTRIBUTE.get(d1, {}).get(d2, "不明")
    await interaction.response.send_message(f"🎲 **属性決定表**: {d1}-{d2} ({name})")

client.run(TOKEN)