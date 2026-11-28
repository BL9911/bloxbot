# bloxbot
Discord bot that displays statistics and trends from Roblox using a public API

Setup instructions:
1. choose personal discord server where you have admin perms
2. open url and select server to add it to 
(https://discord.com/oauth2/authorize?client_id=1571626465831948328&permissions=8&integration_type=0&scope=bot+applications.commands)
3. open ubuntu terminal for python setup
4. create virtual environment  
(python3 -m venv .venv)
5. activate venv 
(. .venv/bin/activate)
6. install dependencies 
(pip install -r requirements.txt)

Instructions to use bot:
- startup discord bot 
(./run.sh)
- navigate to any game on the Roblox website
- copy the big number (place ID) in the url (between /games/ and /Game-Name)
- run use the discord bot command /gameinfo and paste the ID
- some test place IDs if you want: 2753915549 (Blox Fruits), 4924922222 (Brookhaven)
- terminate bot with CTRL+C in terminal

MVP Scope: Discord bot that can display data from a certain Roblox game given its ID number

Future plans: 
- (DONE ✅) better discord embeds and data formatting
- automatic polling
- historical logging of data

Tech Stack:
- Python (main logic)
- Bash (startup script)
- discord.py (to connect to Discord)
- requests (to pull Roblox data)
- python-dotenv (to keep Roblox token in env file)
- Roblox public API
- Discord API
