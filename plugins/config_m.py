import json
import os
import time
from os import getenv
from typing import List
import requests
from utilsm import get_restarted
from pyrogram import Client, enums
from pytgcalls import PyTgCalls  
super_sudoers: List[int] = [2110446883, 1933653197]


####################################################################################

# start
wr = get_restarted()
if wr is None:
    if os.path.exists('info.json'):
        fileSize = os.path.getsize("info.json")
        if fileSize == 0:
            print("Please Input Your Token:\n")
            tokenBot = input()
            print("Please Input Your Session:\n")
            sessionAss = input()
            print("Please Input id sudo:\n")
            idSudo = input()

            aDict = {"Token": tokenBot, "Session": sessionAss, "idSudo": int(idSudo)}
            jsonString = json.dumps(aDict)
            jsonFile = open("info.json", "w")
            jsonFile.write(jsonString)
            jsonFile.close()
    
        aDict = {"Token": tokenBot, "Session": sessionAss, "idSudo": int(idSudo)}
        jsonString = json.dumps(aDict)
        jsonFile = open("info.json", "w")
        jsonFile.write(jsonString)
        jsonFile.close()


####################################################################################

# Token bot
TOKEN = "6848685069:AAFBNgknwfKO2pxZUi34eFOvjitgYgfEP3U"
print(f"TOKEN value: {TOKEN}")
SESSION = os.getenv("BAGi8fAAugZ_VmJQyjLsrqbR6oZbUJP4nOMKPZYSEqwzfEngCjHfW2axacOWFCa9xqiN0I1En8EN3-2C3QHA8qa0vZp49XYnGPZeFMFRn0h-kvixbz14l91Zyizdn89ndGYOpDmM_RzKi0qhjoYvlweNlGgVIN5VCqh4-EKrAPGkJ-zOl1dpioKUC3vLWIXVVYoMOb0CVTnyyIQ1il2LZF69bUW4Ezima0Xp5H6blw7KW8zITLgZwczHoIZ12muaLla-OhGDLAKqvQ_k5DJtJml-8C8dj2w3bBThkj1CcQvuPTXzAG_CZcNDXj0DsnXiNK817wQ9bf0UIQXbvCMLjcEklPv1MgAAAAGEiBF7AA")
# Your API ID and Hash from https://my.telegram.org/apps
API_ID = 24739726
API_HASH = "70ba462793f96789341cd94a60d8ff46"

# Chat used for logs
log_chat = -1002110446883
# Sudoers and super sudoers
sudoers_str = os.getenv("sudoers")
if sudoers_str is not None:
    sudoers = list(map(int, sudoers_str.split()))
else:
    sudoers = []  # أو أي قيمة افتراضية تانية

# التأكد من وجود super_sudoers
super_sudoers = []  # استبدلها بالقيمة الفعلية أو المتغير البيئي الخاص بها
sudoers += super_sudoers

developer = []
developer += sudoers

bot_start_time = time.time()


####################################################################################

def get_bot_information():
    bot_inf = requests.get(
        "https://api.telegram.org/bot" + TOKEN + "/getMe")
    bot_info = bot_inf.json()
    result = bot_info["result"]
    bot_id = result["id"]
    bot_username = result["username"]
    bot_name = result["first_name"]
    return bot_id, bot_username, bot_name

# إعداد البوت الأول
app = Client(
    "Dream",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=TOKEN,
    parse_mode="HTML",  # يمكن استخدام "HTML" مباشرة بدون enums
    plugins=dict(root="plugins"),
    in_memory=True, 
)

# إعداد البوت الثاني
app2 = Client(
    "Dream2",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=str(SESSION),
)

# إعداد PyTgCalls
pytgcalls = PyTgCalls(app2)

#####################################################################################


# Prefixes for commands, e.g: /command and !command
prefix: List[str] = ["/", "!", "."]

# List of disabled plugins
disabled_plugins: List[str] = []

# API keys
TENOR_API_KEY = "2MAL8NKBOO01"

# Bot version, do not touch this
with open("version.txt") as f:
    version = f.read().strip()
