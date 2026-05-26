import httpx
import json
import logging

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

    async def raw_call(self, auth, method, **kwargs):
        if auth == "basic":
            with await self.basic_auth():
                self.last_response = await method(client = self.raw_client, **kwargs)
            return self.last_response.parsed
        elif auth == "token":
            with await self.token_auth():
                self.last_response = await method(client = self.raw_client, **kwargs)
            return self.last_response.parsed
        else:
            raise Exception(f"Unknown auth method {auth}")

    ###
    ### API verbs
    ###

    async def get_version(self):
        return await self.raw_call("basic", raw.system.get_version.asyncio_detailed)

    async def get_token(self,
        username: str | None = None,
    ):
        if self.login not in self.tokens:
            self.tokens[self.login] = {}
        if username is None:
            username = self.username
        if username in self.tokens[self.login]:
            return self.tokens[self.login][username]
        token = await self.raw_call("basic", raw.token.get_token.asyncio_detailed, username = username)
        if isinstance(token, raw.models.Token):
            token = token.access_token
            self.tokens[self.login][username] = token
            return token
        return None

    async def post_user(self,
        user: raw.models.CreateUser,
    ):
        return await self.raw_call("basic", raw.users.post_user.asyncio_detailed, body = user)
        # with await self.basic_auth():
        #     self.last_response = await raw.users.post_user.asyncio_detailed(client = self.raw_client, body = user)
        # if self.last_response.parsed is None:
        #     content = json.loads(self.last_response.content.decode())
        #     print(f"Je ne dirais pas que c'est un échec, mais enfin, ça n'a pas marché: code = {self.last_response.status_code}, detail = {content['detail']}")
        #     raise Exception("Cétoupété", {"infos": self.last_response})
        # print(f"Ze niou youser: {self.last_response}")
        # return self.last_response.parsed

    async def post_domain(self,
        domain: raw.models.CreateDomain,
    ):
        return await self.raw_call("basic", raw.domains.post_domain.asyncio_detailed, body = domain)

    async def get_domains(self):
        return await self.raw_call("basic", raw.domains.get_domains.asyncio_detailed)

    async def get_domain(self,
        domain_name: str,
    ):
        return await self.raw_call("token", raw.domains.get_domain.asyncio_detailed, domain_name = domain_name)


    async def shutdown(self):
        return await self.raw_call("basic", raw.system.internal_shutdown.asyncio_detailed)
        
