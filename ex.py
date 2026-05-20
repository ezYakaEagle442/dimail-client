import dimail_client

client = dimail_client.Client(
    url = "...",
    login = "admin",
    password = "toto",
)

client.add_identity(login = "bob", password = "coincoin")
client.change_identity(login = "admin", password = "toto")
# Alias pour:
# - add_identity(...)
# - as_user("admin")

# token = client.get_token(username = "bob") # username defaults to login
client.use_identity(username = "bob")# default sur None==="login"
client.can_use_identity(username = "bob", auth_mode [= "token"]) # False si j'ai pas le droit d'incarner ce user
    auth_mode = dimail_client.AuthMode.Token
    auth_mode = "token"
# - cas "token" : ais-je le droit de prendre un token à ce nom là
# - cas "basic" : ais-je le mot de passe en stock ?

with client.use_identity(username = "bob") as xxx:
    xxx.do_something(...)
    xxx.do_something_else(...)

machin = client.get_truc(...) # pas en mode token
# Vu que:
# - login = "admin"
# - username = "bob"
# Je ne peux appeler le verbe *que* si j'ai le mot de passe de bob quelque part.

mailboxes = client.get_mailboxes(
    domain = "example.com"
)

mailbox = client.get_mailbox(
    domain = "example.com",
    username = "joe.dalton",
)

mailbox = client.get_mailbox(
    email = "joe.dalton@example.com",
)

domain = client.fix_domain(
    domain = "example.com",
)

client.shutdown()

