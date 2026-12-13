# Rover API wrapper
import aiohttp

class Rover:
    def __init__(self, token, server_id):
        self.token = token
        self.server_id = server_id 

    async def robloxToDiscord(self, robloxId):
        url = f"https://registry.rover.link/api/guilds/{self.server_id}/roblox-to-discord/{robloxId}"
        headers = {
            'Authorization': f"Bearer {self.token}"
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers) as response:
                    if response.status == 200:
                        posts = await response.json()
                        return posts
                    else:
                        print('Error:', response.status)
                        print('Response Content:', await response.text())
                        return None
        except Exception as e:
            return e
    
    async def discordToRoblox(self, discordId):
        url = f"https://registry.rover.link/api/guilds/{self.server_id}/discord-to-roblox/{discordId}"
        headers = {
            'Authorization': f"Bearer {self.token}"
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers) as response:
                    if response.status == 200:
                        posts = await response.json()
                        return posts
                    else:
                        print('Error:', response.status)
                        print('Response Content:', await response.text())
                        return None
        except Exception as e:
            return e
