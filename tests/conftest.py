import pytest
import dimail
import time
import httpx

def wait_server_up(dimail_client):
    count = 0
    while True:
        with dimail_client.use_identity("admin"):
            try:
                tmp = dimail_client.get_version()
                return
            except (httpx.ConnectError, httpx.ReadError, httpx.RemoteProtocolError) as e:
                # print("Le serveur est encore mort")
                time.sleep(.1)
                count += 1
                if count > 50:
                    raise Exception("Waited server 5 seconds, was not enough, stop waiting")
            except Exception as e:
                raise

def wait_server_down(dimail_client):
    count = 0
    while True:
        with dimail_client.use_identity("admin"):
            try:
                tmp = dimail_client.get_version()
                # print("Le serveur est encore en vie")
            except Exception as e:
                # J'ai enfin un échec
                # print("Le serveur est enfin mort")
                return
            if count > 50:
                raise Exception("Le serveur n'est toujours pas mort 5 secondes après.")
            count += 1
            time.sleep(.1)

@pytest.fixture(scope="function")
def client():
    dimail_client = dimail.Client(
        url="http://localhost:8022"
    )
    dimail_client.add_identity(login="admin", password="vroom-password")
    wait_server_up(dimail_client)

    with dimail_client.use_identity("admin"):
        user = dimail_client.post_user(dimail.raw.models.CreateUser(
            name="admin",
            password="vroom-password",
            is_admin=True,
            perms = [],
        ))
        assert dimail_client.last_response.status_code == 201
        assert isinstance(user, dimail.raw.models.User)
    yield dimail_client

    dimail_client.add_identity(login="admin", password="vroom-password")
    with dimail_client.use_identity("admin"):
        dimail_client.shutdown()
    wait_server_down(dimail_client)


