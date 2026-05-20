from .raw import client as raw_client
from .raw import config as raw_config
from .raw import schemas as model

import asyncio
import clientele

class IdContext:
    def __init__(self,
        client,
        mode: str,
        login: str | None = None,
        username: str | None = None,
    ):
        self.client = client
        self.saved_config = { key: value for key, value in client.config.items() }
        if mode == "basic":
            if login is None:
                login = client.username
            if login not in client.identities:
                raise Exception(f"No known password for {login}")
            client.config["auth"] = ( login, client.identities[login]["password"] )
            client.config["headers"] = {}
        elif mode == "token":
            raise Exception("Not yet implemented")
            token = "42" # FIXME Get token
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
        self.client.config = { key: value for key, value in self.saved_config.items() }
        self.client.reconfigure()
        print("On sort")
        return False

class NameContext:
    def __init__(self,
        client,
        username: str,
    ):
        self.client = client
        self.saved_username = client.username
        client.username = username

    def __enter__(self):
        print("In NameContext")
        return self.client

    def __exit__(self, exception_type, exception_value, exception_traceback):
        self.client.username = self.saved_username
        self.client.reconfigure()
        print("Leaving NameContext")
        return False

class Client:
    def __init__(self,
        url: str,
        login: str | None = None,
        password: str | None = None,
        username: str | None = None,
    ):
        self.identities = {}
        self.tokens = {}
        self.url = url
        self.raw_client = raw_client.client
        self.username = None
        self.config = {
            "base_url": url,
            "auth": None,
            "headers": {},
        }

        if login is not None:
            self.add_identity(
                login = login,
                password = password,
            )

        if username is not None:
            self.use_identity(
                username = username,
            )

    def reconfigure(self):
        print(f"Re-configure avec {self.config}")
        self.raw_client.configure(
            config = clientele.api.BaseConfig(
                **self.config
            )
        )

    def add_identity(self,
        login: str,
        password: str,
    ):
        if login not in self.identities:
            self.identities[login] = {}

        self.identities[login]["password"] = password

        with IdContext(self, mode="basic", login=login) as xxx:
            version = asyncio.run(raw_client.get_version_system_version_get())
        print(version.version)

    def use_identity(self,
        username: str,
    ):
        return NameContext(self, username = username)

#        if username in self.identities:
#            self.config["auth"] = ( username, self.identities[username]["password"] )


    def get_token(self,
        username: str | None = None,
    ):
        with IdContext(self, mode="basic"):
            token = asyncio.run(raw_client.login_for_access_token_token(username = username))
        print(token)

    def post_user(self,
        user: model.CreateUser,
    ):
        with IdContext(self, mode="basic"):
            user = asyncio.run(raw_client.post_user_users(user))
        print(user)
