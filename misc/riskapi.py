# RiskAPI wrapper
import aiohttp
import asyncio
import json 

class RiskAPI:
    def __init__(self, token):
        self.token = token

    async def postBan(self, user, reason, logsLink, expiresIn, bannedBy):
        url = f"https://staff.riskuniversalis.org/api/bans/post-ban-proxy/{bannedBy}"
        headers = {
            'Cookie': f"sessionToken={self.token}"
        }
        payload = {
            "user": user,
            "reason": reason,
            "logsLink": logsLink,
            "expiresIn": expiresIn,
            "appealable": True
        }
    
        async with aiohttp.ClientSession() as session:
            async with session.post(url, data=payload, headers=headers) as response:
                __import__('pprint').pprint(response.status)
                res = await response.json()
                __import__('pprint').pprint(res)
                return response.status

    async def deleteBan(self, user):
        url = f"https://staff.riskuniversalis.org/api/bans/delete-ban/{user}"
        headers = {
            'Cookie': f"sessionToken={self.token}"
        }
        async with aiohttp.ClientSession() as session:
            async with session.delete(url, headers=headers) as response:
                __import__('pprint').pprint(response.status)
                res = await response.json()
                __import__('pprint').pprint(res)
                return response.status

    async def getBanHistory(self, user):
        url = f"https://staff.riskuniversalis.org/api/bans/get-ban-history/{user}"
        headers = {
            'Cookie': f"sessionToken={self.token}"
        }
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                __import__('pprint').pprint(response.status)
                res = await response.json()
                __import__('pprint').pprint(res)
                return res
