import httpx
import json

from . import raw2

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

class Client:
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
        self.raw_client = raw2.dimail_api_client.Client(base_url = "coincoin")
        self.raw_client.set_httpx_client(
            httpx.Client(**self.config)
        )
        self.raw_client.set_async_httpx_client(
            httpx.AsyncClient(**self.config)
        )

    async def add_identity(self,
        login: str,
        password: str,
    ):
        if login not in self.identities:
            self.identities[login] = {}

        self.identities[login]["password"] = password

        # Try to get version to see if the creds are valid
        with await self.use_identity(login):
            await self.get_version()

    async def use_identity(self,
        username: str,
    ):
        return NameContext(self, username = username)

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
            version = await raw2.system.get_version_system_version_get.asyncio(client = self.raw_client)
        print(version.version)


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
            token = await raw2.token.login_for_access_token_token_get.asyncio(client = self.raw_client, username = username)
        print(token)
        self.tokens[self.login][username] = token.access_token
        return token.access_token

    async def post_user(self,
        user: raw2.models.CreateUser,
    ):
        with await self.basic_auth():
            user = await raw2.users.post_user_users_post.asyncio_detailed(client = self.raw_client, body = user)
        if user.parsed is None:
            content = json.loads(user.content.decode())
            print(f"Je ne dirais pas que c'est un échaec, mais enfin, ça n'a pas marché: code = {user.status_code}, detail = {content['detail']}")
            raise Exception("Cétoupété", {"infos": user})
        print(f"Ze niou youser: {user}")
        return user.parsed

    async def get_domains(self):
        with await self.basic_auth():
            domains = await raw2.domains.get_domains.asyncio(client = self.raw_client) # log_request = "force")
        print(domains)
        return domains

    async def get_domain(self,
        domain_name: str,
    ):
        with await self.token_auth():
            domain = await raw2.domains.get_domain_domains_domain_name_get.asyncio(client = self.raw_client, domain_name = domain_name)
        print(domain)
        return domain


