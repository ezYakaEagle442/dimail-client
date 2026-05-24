import httpx
import logging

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
        return self.client

    def __exit__(self, exception_type, exception_value, exception_traceback):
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
        return self.client

    def __exit__(self, exception_type, exception_value, exception_traceback):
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
        log = logging.getLogger(__name__)
        log.debug(f"Re-configuring dimail client with {self.config}")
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

