from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.mailbox_force_password import MailboxForcePassword
from ...models.new_mailbox import NewMailbox
from ...types import Response


def _get_kwargs(
    domain_name: str,
    user_name: str,
    *,
    body: MailboxForcePassword,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/domains/{domain_name}/mailboxes/{user_name}/force_password".format(
            domain_name=quote(str(domain_name), safe=""),
            user_name=quote(str(user_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | NewMailbox | None:
    if response.status_code == 200:
        response_200 = NewMailbox.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 410:
        response_410 = cast(Any, None)
        return response_410

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError | NewMailbox]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain_name: str,
    user_name: str,
    *,
    client: AuthenticatedClient,
    body: MailboxForcePassword,
) -> Response[Any | HTTPValidationError | NewMailbox]:
    """Force Password

     Force the password of a mailbox in dovecot and OX

    Args:
        domain_name (str):
        user_name (str):
        body (MailboxForcePassword): Contains a (clear text) password for forcing a mailbox's
            password

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NewMailbox]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        user_name=user_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    domain_name: str,
    user_name: str,
    *,
    client: AuthenticatedClient,
    body: MailboxForcePassword,
) -> Any | HTTPValidationError | NewMailbox | None:
    """Force Password

     Force the password of a mailbox in dovecot and OX

    Args:
        domain_name (str):
        user_name (str):
        body (MailboxForcePassword): Contains a (clear text) password for forcing a mailbox's
            password

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NewMailbox
    """

    return sync_detailed(
        domain_name=domain_name,
        user_name=user_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    domain_name: str,
    user_name: str,
    *,
    client: AuthenticatedClient,
    body: MailboxForcePassword,
) -> Response[Any | HTTPValidationError | NewMailbox]:
    """Force Password

     Force the password of a mailbox in dovecot and OX

    Args:
        domain_name (str):
        user_name (str):
        body (MailboxForcePassword): Contains a (clear text) password for forcing a mailbox's
            password

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NewMailbox]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        user_name=user_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    domain_name: str,
    user_name: str,
    *,
    client: AuthenticatedClient,
    body: MailboxForcePassword,
) -> Any | HTTPValidationError | NewMailbox | None:
    """Force Password

     Force the password of a mailbox in dovecot and OX

    Args:
        domain_name (str):
        user_name (str):
        body (MailboxForcePassword): Contains a (clear text) password for forcing a mailbox's
            password

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NewMailbox
    """

    return (
        await asyncio_detailed(
            domain_name=domain_name,
            user_name=user_name,
            client=client,
            body=body,
        )
    ).parsed
