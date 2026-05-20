import dimail

client = dimail.Client(
    url = "http://127.0.0.1:8000",
    login = "admin",
    password = "toto",
)

if False:
    with client.use_identity("admin"):
        client.post_user(
            user = dimail.raw.schemas.CreateUser(
                name = "admin",
                password = "toto",
                is_admin = True,
                perms = [],
                acls = [],
                identities = [],
            )
        )

with client.use_identity("admin"):
    client.get_token()

