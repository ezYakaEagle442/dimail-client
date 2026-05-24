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
            user = await client.post_user(
                user = dimail.raw.models.CreateUser(
                    name = "admin",
                    password = "admin",
                    is_admin = True,
                    perms = [],
                    acls = [],
                    identities = [],
                )
            )
            print(f"User created: {user}")

    with client.use_identity("admin"):
        token = await client.get_token()
        print(f"Got token: {token}")
        domains = await client.get_domains()
        print(f"Domains: {domains}")
        try:
            domain = await client.get_domain("example.com")
            print(f"Domain: {domain}")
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
        user = client.post_user(
            user = dimail.raw.models.CreateUser(
                name = "admin",
                password = "admin",
                is_admin = True,
                perms = [],
                acls = [],
                identities = [],
            )
        )
        print(f"User created: {user}")

with client.use_identity("admin"):
    token = client.get_token()
    print(f"Got token: {token}")
    domains = client.get_domains()
    print(f"Domains: {domains}")
    try:
        domain = client.get_domain("example.com")
        print(f"Domain: {domain}")
    except Exception as e:
        print(f"Exception: {e}")
    domain = client.post_domain(dimail.raw.models.CreateDomain(
        name = "example.com",
        features = [ dimail.raw.models.DomainFeature.MAILBOX ],
    ))
    print(f"New domain: {domain}")


