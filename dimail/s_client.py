# This file have been generated automaticaly. Do not edit it manualy.
import httpx
import json
import logging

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

    def raw_call(self, auth, method, **kwargs):
        if auth == "basic":
            with self.basic_auth():
                self.last_response = method(client = self.raw_client, **kwargs)
            return self.last_response.parsed
        elif auth == "token":
            with self.token_auth():
                self.last_response = method(client = self.raw_client, **kwargs)
            return self.last_response.parsed
        else:
            raise Exception(f"Unknown auth method {auth}")

    ###
    ### API verbs
    ###

    def get_version(self):
        return self.raw_call("basic", raw.system.get_version.sync_detailed)

    def get_token(self,
        username: str | None = None,
    ):
        if self.login not in self.tokens:
            self.tokens[self.login] = {}
        if username is None:
            username = self.username
        if username in self.tokens[self.login]:
            return self.tokens[self.login][username]
        token = self.raw_call("basic", raw.token.get_token.sync_detailed, username = username)
        if isinstance(token, raw.models.Token):
            token = token.access_token
            self.tokens[self.login][username] = token
            return token
        return None

    def post_user(self,
        user: raw.models.CreateUser,
    ):
        return self.raw_call("basic", raw.users.post_user.sync_detailed, body = user)
        # with self.basic_auth():
        #     self.last_response = raw.users.post_user.sync_detailed(client = self.raw_client, body = user)
        # if self.last_response.parsed is None:
        #     content = json.loads(self.last_response.content.decode())
        #     print(f"Je ne dirais pas que c'est un échec, mais enfin, ça n'a pas marché: code = {self.last_response.status_code}, detail = {content['detail']}")
        #     raise Exception("Cétoupété", {"infos": self.last_response})
        # print(f"Ze niou youser: {self.last_response}")
        # return self.last_response.parsed

    def post_domain(self,
        domain: raw.models.CreateDomain,
    ):
        return self.raw_call("basic", raw.domains.post_domain.sync_detailed, body = domain)

    def get_domains(self):
        return self.raw_call("basic", raw.domains.get_domains.sync_detailed)

    def get_domain(self,
        domain_name: str,
    ):
        return self.raw_call("token", raw.domains.get_domain.sync_detailed, domain_name = domain_name)


    def shutdown(self):
        return self.raw_call("basic", raw.system.internal_shutdown.sync_detailed)
        
