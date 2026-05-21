from .raw import client as raw_client
from .raw import config as raw_config
from .raw import schemas as model

import asyncio
import clientele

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
        self.raw_client = raw_client.client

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
        self.raw_client.configure(
            config = clientele.api.BaseConfig(
                **self.config
            )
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
            version = await raw_client.get_version_system_version_get()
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
            token = await raw_client.login_for_access_token_token(username = username)
        print(token)
        self.tokens[self.login][username] = token.access_token
        return token.access_token

    async def post_user(self,
        user: model.CreateUser,
    ):
        with await self.basic_auth():
            user = await raw_client.post_user_users(user)
        print(user)
        return user

    async def get_domains(self):
        with await self.basic_auth():
            domains = await raw_client.get_domains(log_request = "force")
        print(domains.root)
        return domains

    async def get_domain(self,
        domain_name: str,
    ):
        with await self.token_auth():
            domain = await raw_client.get_domain_domains(domain_name = domain_name, log_request = "normal")
        print(domain)
        return domain
