# This file have been generated automaticaly. Do not edit it manualy.
import httpx
import json

from . import base
from . import raw

class Client(base.BaseClient):
    ###
    ### Auth contexts
    ###

    def basic_auth(self):
        return base.IdContext(self, mode = "basic")

    def token_auth(self):
        return base.IdContext(self, mode = "token", token = self.get_token())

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
        print(f"Ze niou youser: {self.last_response}")
        return self.last_response.parsed

    def get_domains(self):
        with self.basic_auth():
            self.last_response = raw.domains.get_domains.sync_detailed(client = self.raw_client) # log_request = "force")
        return self.last_response.parsed

    def get_domain(self,
        domain_name: str,
    ):
        with self.token_auth():
            domain = raw.domains.get_domain.sync_detailed(client = self.raw_client, domain_name = domain_name)
        return self.last_response.parsed

