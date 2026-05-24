import httpx
import json

from . import raw

class IdContext:
    def __init__(self,
        client,
        mode: str,
        token: str | None = None,
    ):
        self.client = client
        self.saved_config = { key: value for key, value in client.config.items() }
        self.mode = mode
        if mode == "basic":
            login = client.username
            if login not in client.identities:
                raise Exception(f"No known password for {login}")
            client.config["auth"] = ( login, client.identities[login]["password"] )
            client.config["headers"] = {}
        elif mode == "token":
            client.config["auth"] = None
            client.config["headers"] = {
                "Authorization": f"Bearer {token}"
            }
        else:
            raise Exception(f"Unknwon auth mode {mode}")
        self.client.reconfigure()
        
    def __enter__(self):
        print("On entre")
        return self.client

    def __exit__(self, exception_type, exception_value, exception_traceback):
        print("On sort")
        self.client.config = { key: value for key, value in self.saved_config.items() }
        self.client.reconfigure()
        return False

class NameContext:
    def __init__(self,
        client,
        username: str,
    ):
        self.client = client
        self.username = username
        self.saved_login = client.login
        self.saved_username = client.username

        client.username = username
        if username in client.identities:
            client.login = username

    def __enter__(self):
        print(f"In NameContext {self.username}")
        return self.client

    def __exit__(self, exception_type, exception_value, exception_traceback):
        print(f"Leaving NameContext {self.username}")
        self.client.username = self.saved_username
        self.client.login = self.saved_login
        return False

class BaseClient:
    def __init__(self,
        url: str,
    ):
        self.identities = {}
        self.tokens = {}

        # Those fields will be changed dynamically by the contexts described above.
        self.login = None
        self.username = None
        self.config = {
            "base_url": url,
            "auth": None,
            "headers": {},
        }

    def reconfigure(self):
        print(f"Re-configure avec {self.config}")
        self.raw_client = raw.api_client.Client(base_url = "coincoin")
        self.raw_client.set_httpx_client(
            httpx.Client(**self.config)
        )
        self.raw_client.set_async_httpx_client(
            httpx.AsyncClient(**self.config)
        )

    def add_identity(self,
        login: str,
        password: str,
    ):
        if login not in self.identities:
            self.identities[login] = {}

        self.identities[login]["password"] = password

        # Try to get version to see if the creds are valid
        #with await self.use_identity(login):
        #    await self.get_version()

    def use_identity(self,
        username: str,
    ):
        return NameContext(self, username = username)

class AsyncClient(BaseClient):
    ###
    ### Auth contexts
    ###

    async def basic_auth(self):
        return IdContext(self, mode = "basic")

    async def token_auth(self):
        return IdContext(self, mode = "token", token = await self.get_token())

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

class Client(BaseClient):
    ###
    ### Auth contexts
    ###

    def basic_auth(self):
        return IdContext(self, mode = "basic")

    def token_auth(self):
        return IdContext(self, mode = "token", token = self.get_token())

    ###
    ### API verbs
    ###

    def get_version(self):
        with self.basic_auth():
            self.last_response = raw.system.get_version.sync_detailed(client = self.raw_client)
        return self.last_response.parsed

    def get_token(self,
        username: str | None = None,
    ):
        if self.login not in self.tokens:
            self.tokens[self.login] = {}
        if username is None:
            username = self.username
        if username in self.tokens[self.login]:
            return self.tokens[self.login][username]
        with self.basic_auth():
            self.last_response = raw.token.get_token.sync_detailed(client = self.raw_client, username = username)
        if self.last_response.parsed is not None:
            token = self.last_response.parsed.access_token
            print(token)
            self.tokens[self.login][username] = token
            return token
        return None

    def post_user(self,
        user: raw.models.CreateUser,
    ):
        with self.basic_auth():
            self.last_response = raw.users.post_user.sync_detailed(client = self.raw_client, body = user)
        if self.last_response.parsed is None:
            content = json.loads(self.last_response.content.decode())
            print(f"Je ne dirais pas que c'est un échaec, mais enfin, ça n'a pas marché: code = {self.last_response.status_code}, detail = {content['detail']}")
            raise Exception("Cétoupété", {"infos": self.last_response})
        print(f"Ze niou youser: {self.last_response.parsed}")
        return self.last_response.parsed

    def get_domains(self):
        with self.basic_auth():
            self.last_response = raw.domains.get_domains.sync_detailed(client = self.raw_client) # log_request = "force")
        return self.last_response.parsed

    def get_domain(self,
        domain_name: str,
    ):
        with self.token_auth():
            self.last_response = raw.domains.get_domain.sync_detailed(client = self.raw_client, domain_name = domain_name)
        return self.last_response.parsed


