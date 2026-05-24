import dimail
import clientele
import asyncio

async def main():
    client = dimail.AsyncClient(
        url = "http://127.0.0.1:8000",
    )
    client.add_identity(login = "admin", password = "admin")

    # Si le serveur API est vierge, il faut créer l'admin:
    if True:
        with client.use_identity("admin"):
            await client.post_user(
                user = dimail.raw.models.CreateUser(
                    name = "admin",
                    password = "admin",
                    is_admin = True,
                    perms = [],
                    acls = [],
                    identities = [],
                )
            )

    with client.use_identity("admin"):
        await client.get_token()
        await client.get_domains()
        try:
            await client.get_domain("example.com")
        except Exception as e:
            print(f"Exception: {e}")


asyncio.run(main())

client = dimail.Client(
    url = "http://127.0.0.1:8000",
)
client.add_identity(login = "admin", password = "admin")

# Si le serveur API est vierge, il faut créer l'admin:
if True:
    with client.use_identity("admin"):
        client.post_user(
            user = dimail.raw.models.CreateUser(
                name = "admin",
                password = "admin",
                is_admin = True,
                perms = [],
                acls = [],
                identities = [],
            )
        )

with client.use_identity("admin"):
    client.get_token()
    client.get_domains()
    try:
        client.get_domain("example.com")
    except Exception as e:
        print(f"Exception: {e}")



