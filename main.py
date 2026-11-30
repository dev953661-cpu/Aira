import os
import random
import re
import discord
from discord.ext import commands
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"AIRA is Online!")
    def log_message(self, format, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

keep_alive()
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# ================= ROASTS - 30+ =================
roasts = [
    "Bhai leave it, you can't do it!",
    "Bhai your brain is on airplane mode!",
    "Bhai you are so slow, even a turtle will win!",
    "Bhai you better stay quiet, that's best!",
    "Bhai tu itna pro hai ki tutorial dekh ke bhi fail ho jata hai!",
    "Bhai tera gameplay dekh ke mera phone hang ho gaya!",
    "Bhai tu roast nahi, toast hai, sab sek dete hain!",
    "Bhai tu exam me bhi Google pe bharosa karta hai!",
    "Bhai teri English dekh ke dictionary ne suicide kar liya!",
    "Bhai tu itna lazy hai, aalsi bhi tujhse inspire hota hai!",
    "Bhai tu bolta kam hai, bakwas zyada hai!",
    "Bhai teri smile dekh ke WiFi disconnect ho gaya!",
    "Bhai tu agar 1 rupee hota na, to bhi khota hota!",
    "Bhai tera dimaag 2G speed pe chalta hai!",
    "Bhai tu game me bhi AFK rehta hai, real life me bhi AFK hai!",
    "Bhai tu itna overthink karta hai, sochne se pehle hi thak jata hai!",
    "Bhai tu legend nahi, lag-end hai!",
    "Bhai tera aim dekh ke enemy ne khud ko surrender kar diya!",
    "Bhai tu maths me itna weak hai, calculator bhi tujhe dekh ke ro de!",
    "Bhai tu itna noob hai, bot bhi tujhe kill karke flex karta hai!",
    "Bhai teri strategy dekh ke Nunu bhi retire ho gaya!",
    "Bhai tu lobby me aate hi sab bolte hain - aa gaya free kill!",
    "Bhai tera rank dekh ke bronze bhi sharma jaye!",
    "Bhai tu chat me type karta hai, game me koi sunta nahi!",
    "Bhai tu itna slow type karta hai, message bhejte bhejte match khatam!",
    "Bhai teri wali bhi bolti hai - bhai rehne de!",
    "Bhai tu homework bhi ChatGPT se karwata hai, fir bhi galat!",
    "Bhai tu itna bhoolakkad hai, khud ka naam bhi bhool jata hai!",
    "Bhai tera comeback itna weak hai, log hasna bhi bhool jate hain!",
    "Bhai tu pro banne chala tha, noob ka certificate leke aa gaya!",
]

# ================= 11th ECONOMICS - FULL =================
eco_data = {
    "elasticity": "**Price Elasticity of Demand (Ed)**\nFormula: Ed = % Change in Qd / % Change in Price\nEd = (ΔQ/Q) ÷ (ΔP/P)\nExample: P 10 se 12, Q 100 se 80\nΔP=2, ΔQ=-20\nEd = (-20/100) / (2/10) = -1\n**Answer: Unitary Elastic**\nAgar Ed > 1 = Elastic, Ed < 1 = Inelastic, Ed = 1 = Unitary",
    "demand": "**Law of Demand:** Price ⬆️ = Demand ⬇️, Price ⬇️ = Demand ⬆️\nDemand Function: Qd = a - bP\nExample: Qd = 100 - 2P, P=10\nQd = 100 - 20 = 80",
    "supply": "**Law of Supply:** Price ⬆️ = Supply ⬆️\nSupply Function: Qs = a + bP\nExample: Qs = 20 + 3P, P=10\nQs = 20 + 30 = 50",
    "equilibrium": "**Market Equilibrium:**\nJaha Demand = Supply, wahi Equilibrium hai.\nQd = Qs\nExample: Qd = 100 - 2P, Qs = 20 + 2P\n100 - 2P = 20 + 2P\n80 = 4P, P = 20, Q = 60",
    "national income": "**National Income - 3 Methods:**\n1. Product: GDP = Final Goods ka Value\n2. Income: NNP = Rent + Wages + Interest + Profit\n3. Expenditure: GDP = C + I + G + (X - M)\nNNP = GDP - Depreciation + NFIA",
    "gdp": "**GDP Numerical:**\nGDP = C + I + G + (X - M)\nExample: C=500, I=200, G=300, X=150, M=100\nGDP = 500+200+300+50 = 1050",
    "gnp": "**GNP = GDP + Net Factor Income from Abroad**\nExample: GDP=1000, NFIA=50\nGNP = 1050",
    "mean": "**Mean = Sum / N**\nExample: 10, 20, 30\nMean = 60 / 3 = 20",
    "median": "**Median = Beech wali value**\nExample: 5, 10, 15, 20, 25\nMedian = 15",
    "mode": "**Mode = Sabse zyada baar aane wali value**\nExample: 2, 3, 3, 5, 3\nMode = 3",
    "range": "**Range = Max - Min**\nExample: Max 90, Min 10\nRange = 80",
    "consumer": "**Consumer Equilibrium:**\nMUx / Px = MUy / Py\nExample: MUx=20, Px=5, MUy=16, Py=4\n20/5 = 4, 16/4 = 4 -> Equilibrium me hai!",
    "cost": "**Cost:**\nTC = TFC + TVC\nAC = TC / Q\nMC = ΔTC / ΔQ\nExample: TC 100 se 150, Q 10 se 15\nMC = 50 / 5 = 10",
    "revenue": "**Revenue:**\nTR = P x Q\nAR = TR / Q = P\nMR = ΔTR / ΔQ",
    "utility": "**Total Utility (TU) & Marginal Utility (MU):**\nMU = TU(n) - TU(n-1)\nExample: TU 1st unit=10, 2nd=18\nMU 2nd = 18-10 = 8",
    "production": "**Production Function:**\nTP = Total Product, AP = TP / Units, MP = ΔTP / ΔUnits\nLaw of Variable Proportions: Pehle MP badhta hai, fir ghatta hai, fir negative!",
    "money": "**Money & Banking:**\nMoney Multiplier = 1 / CRR\nExample: CRR = 10% = 0.10\nMultiplier = 1 / 0.10 = 10\nTotal Credit = 1000 x 10 = 10000",
    "inflation": "**Inflation:**\nPrice level badhna = Inflation\nReal Income = (Nominal Income / Price Index) x 100",
    "unemployment": "**Unemployment Rate = (Unemployed / Labour Force) x 100**\nExample: Unemployed 20, Labour Force 200\nRate = 20/200 x 100 = 10%",
    "poverty": "**Poverty Line:** India me calorie based - Rural 2400 cal, Urban 2100 cal per day.",
}

def calc_eco(text):
    # Numbers nikalna - jaise elasticity ke liye
    nums = [float(x) for x in re.findall(r"\d+\.?\d*", text)]
    if "elasticity" in text and len(nums) >= 4:
        # P1, P2, Q1, Q2 maan ke
        p1, p2, q1, q2 = nums[0], nums[1], nums[2], nums[3]
        dp = p2 - p1
        dq = q2 - q1
        if p1 != 0 and q1 != 0 and dp != 0:
            ed = (dq/q1) / (dp/p1)
            return f"**AIRA ne Calculate kar diya! 📚**\nP1={p1}, P2={p2}, Q1={q1}, Q2={q2}\nΔP={dp}, ΔQ={dq}\nEd = (ΔQ/Q1) / (ΔP/P1) = ({dq}/{q1}) / ({dp}/{p1}) = **{ed:.2f}**\n" + ("Elastic hai! 🔥" if abs(ed) > 1 else "Inelastic hai!" if abs(ed) < 1 else "Unitary Elastic hai!")
    if "mean" in text and len(nums) >= 2:
        m = sum(nums)/len(nums)
        return f"**Mean = Sum / N**\nSum = {sum(nums)}, N = {len(nums)}\n**Mean = {m:.2f}**"
    if "gdp" in text and len(nums) >= 5:
        c,i,g,x,mm = nums[0],nums[1],nums[2],nums[3],nums[4]
        gdp = c+i+g+(x-mm)
        return f"**GDP = C+I+G+(X-M)**\n= {c}+{i}+{g}+({x}-{mm}) = **{gdp}**"
    return None

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} - AIRA IS LIVE!")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    msg = message.content.lower().strip()
    # Spaces / extra hatana
    clean = re.sub(r"[^a-z0-9 ]", "", msg)

    # 1. IAM PRO
    if clean in ["iam pro", "i am pro", "im pro", "i m pro", "mai pro hu", "main pro hu", "me pro hu", "iam proo"]:
        await message.channel.send("who said?🙅‍♀️")
        return
    # 2. IAM HUNGRY
    if clean in ["iam hungry", "i am hungry", "im hungry", "i m hungry", "mujhe bhook lagi", "bhook lagi", "bhook lag rahi"]:
        await message.channel.send("same same")
        return
    # 3. TRI9PLE ALWAYS
    if "tri9ple" in clean and "always" in clean:
        await message.channel.send("Always cooked🤣")
        return
    # 5. SUPERNOVA
    if clean == "supernova" or clean == "supernova op":
        await message.channel.send("my goat⚔️")
        return
    # GOOD MORNING / NIGHT
    if clean in ["good morning", "gm", "good morning aira", "good morning bhai"]:
        await message.channel.send("Iam lazy ehhh")
        return
    if clean in ["good night", "gn", "good night aira", "good night bhai"]:
        await message.channel.send("I wanna play more xD")
        return

    # 4. ECONOMICS - MAIN FEATURE
    if msg.startswith("!eco") or "economics" in msg or "eco numerical" in msg or "11th economics" in msg or "eco " in msg:
        # Pehle calculate try karo
        calc = calc_eco(msg)
        if calc:
            await message.channel.send(calc)
            return
        for key, ans in eco_data.items():
            if key in msg:
                await message.channel.send(ans)
                return
        await message.channel.send(
            "**AIRA - 11th Economics Solver 📚**\n"
            "Bhai aise puch:\n`!eco elasticity` `!eco demand` `!eco supply` `!eco equilibrium`\n"
            "`!eco gdp` `!eco national income` `!eco mean` `!eco median` `!eco mode`\n"
            "`!eco cost` `!eco revenue` `!eco consumer` `!eco money` `!eco inflation`\n\n"
            "**Calculator wala:** `!eco elasticity 10 12 100 80` likh, main khud solve karke dungi!\n"
            "Aur apna pura question bhi bhej sakta hai!"
        )
        return

    # 4. ROASTING
    if msg.startswith("!roast") or clean in ["roast me", "roast", "roast karo"]:
        await message.channel.send(random.choice(roasts))
        return
    if "aira" in clean and "roast" in clean:
        await message.channel.send(random.choice(roasts))
        return

    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send("Hello bhai! AIRA is here ⚔️ Nunu se zyada advance!")

@bot.command()
async def roast(ctx, member: discord.Member = None):
    if member:
        await ctx.send(f"{member.mention} {random.choice(roasts)}")
    else:
        await ctx.send(random.choice(roasts))

@bot.command()
async def eco(ctx, *, topic=""):
    topic = topic.lower()
    calc = calc_eco(topic)
    if calc:
        await ctx.send(calc)
        return
    for key, ans in eco_data.items():
        if key in topic:
            await ctx.send(ans)
            return
    await ctx.send("Bhai `!eco elasticity` / `!eco gdp` / `!eco demand` aise likh!")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! {round(bot.latency*1000)}ms")

@bot.command()
async def helpme(ctx):
    await ctx.send("**AIRA COMMANDS ⚔️**\n`Iam pro` `Iam hungry` `TRI9PLE always` `Supernova` `Good Morning` `Good Night`\n`!roast` `!roast @user`\n`!eco elasticity` `!eco gdp` - Economics Solver")

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    print("ERROR: DISCORD_TOKEN nahi mila!")
else:
    bot.run(TOKEN)
