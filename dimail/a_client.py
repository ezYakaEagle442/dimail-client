import httpx
import json

from . import base
from . import raw

class AsyncClient(base.BaseClient):
    ###
    ### Auth contexts
    ###

    async def basic_auth(self):
        return base.IdContext(self, mode = "basic")

    async def token_auth(self):
        return base.IdContext(self, mode = "token", token = await self.get_token())

    ###
    ### API verbs
    ###

    async def get_version(self):
        with await self.basic_auth():
            self.last_response = await raw.system.get_version.asyncio_detailed(client = self.raw_client)
        return self.last_response.parsed


    async def get_token(self,
        username: str | None = None,
    ):
        if self.login not in self.tokens:
            self.tokens[self.login] = {}
        if username is None:
            username = self.username
        if username in self.tokens[self.login]:
            return self.tokens[self.login][username]
        with await self.basic_auth():
            self.last_response = await raw.token.get_token.asyncio_detailed(client = self.raw_client, username = username)
        if self.last_response.parsed is not None:
            token = self.last_response.parsed.access_token
            self.tokens[self.login][username] = token
            return token
        return None

    async def post_user(self,
        user: raw.models.CreateUser,
    ):
        with await self.basic_auth():
            self.last_response = await raw.users.post_user.asyncio_detailed(client = self.raw_client, body = user)
        if self.last_response.parsed is None:
            content = json.loads(self.last_response.content.decode())
            print(f"Je ne dirais pas que c'est un échaec, mais enfin, ça n'a pas marché: code = {self.last_response.status_code}, detail = {content['detail']}")
            raise Exception("Cétoupété", {"infos": self.last_response})
        print(f"Ze niou youser: {self.last_response}")
        return self.last_response.parsed

    async def get_domains(self):
        with await self.basic_auth():
            self.last_response = await raw.domains.get_domains.asyncio_detailed(client = self.raw_client) # log_request = "force")
        return self.last_response.parsed

    async def get_domain(self,
        domain_name: str,
    ):
        with await self.token_auth():
            domain = await raw.domains.get_domain.asyncio_detailed(client = self.raw_client, domain_name = domain_name)
        return self.last_response.parsed

