import discord
from discord.ext import commands
import random
import re

TOKEN = "my token"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"已登入 {bot.user}")


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.strip()

    # =========================
    # 🎲 普通骰 XdY
    # 例：3d6
    # =========================
    dice_match = re.fullmatch(r"(\d+)d(\d+)", content)
    if dice_match:
        rolls = int(dice_match.group(1))
        sides = int(dice_match.group(2))

        results = [random.randint(1, sides) for _ in range(rolls)]
        total = sum(results)

        await message.channel.send(f"{content} → {results} = {total}")
        return

    # =========================
    # 🔮 運勢
    # =========================
    if content == "運勢":
        fortunes = ["大吉", "中吉", "小吉", "凶", "大凶"]
        await message.channel.send(f"今日運勢 → {random.choice(fortunes)}")
        return

    # =========================
    # 🎯 隨機
    # 例：隨機 吃飯 睡覺 打電動
    # =========================
    if content.startswith("隨機"):
        parts = content.split()
        if len(parts) >= 2:
            choice = random.choice(parts[1:])
            await message.channel.send(f"隨機結果 → {choice}")
        else:
            await message.channel.send("請輸入選項，例如：隨機 A B C")
        return

    # ==============================
    # COC6 判定（CCB）
    # ==============================
    ccb_match = re.match(r"^ccb<=?(\d+)(?:\s*<(.*?)>)?$", content, re.IGNORECASE)
    if ccb_match:
        target = int(ccb_match.group(1))
        skill = ccb_match.group(2)

        roll = random.randint(1, 100)

        if 1 <= roll <= 5:
            result = "大成功"
        elif 96 <= roll <= 100:
            result = "大失敗"
        elif roll <= target:
            result = "成功"
        else:
            result = "失敗"

        skill_text = f" <{skill}>" if skill else ""

        await message.channel.send(
            f"CCB<={target}{skill_text} (1D100<={target}) ＞ {roll} ＞ {result}"
        )
        return

    # ==============================
    # COC7 判定（CC）
    # ==============================
    cc_match = re.match(r"^cc<=?(\d+)(?:\s*<(.*?)>)?$", content, re.IGNORECASE)
    if cc_match:
        target = int(cc_match.group(1))
        skill = cc_match.group(2)

        roll = random.randint(1, 100)

        if roll == 1:
            result = "大成功"
        elif roll <= target / 5:
            result = "極限成功"
        elif roll <= target / 2:
            result = "困難成功"
        elif roll <= target:
            result = "成功"
        elif roll >= 96:
            result = "大失敗"
        else:
            result = "失敗"

        skill_text = f" <{skill}>" if skill else ""

        await message.channel.send(
            f"CC<={target}{skill_text} (1D100<={target}) ＞ {roll} ＞ {result}"
        )
        return


bot.run(TOKEN)
