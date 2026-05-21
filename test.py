import dimail
import clientele
import asyncio

async def main():
    client = dimail.Client(
        url = "http://127.0.0.1:8000",
    )
    await client.add_identity(login = "admin", password = "toto")

    # Si le serveur API est vierge, il faut créer l'admin:
    if False:
        with await client.use_identity("admin"):
            await client.post_user(
                user = dimail.raw.schemas.CreateUser(
                    name = "admin",
                    password = "toto",
                    is_admin = True,
                    perms = [],
                    acls = [],
                    identities = [],
                )
            )

    with await client.use_identity("admin"):
        await client.get_token()
        await client.get_domains()
        try:
            await client.get_domain("example.com")
        except clientele.api.exceptions.HTTPStatusError as e:
            print(f"Reason: {e.reason}")
            print(f"Response: {e.response}")
            if e.response.status_code == 404:
                print("Not found")


asyncio.run(main())
