import pytest
import dimail
import time



@pytest.fixture(scope="function")
def client():
    time.sleep(1)
    dimail_client = dimail.Client(
        url="http://localhost:8022"
    )
    dimail_client.add_identity(login="admin", password="vroom-password")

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
    time.sleep(2)
