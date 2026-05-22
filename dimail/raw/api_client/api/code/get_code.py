from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.authentication import Authentication
from ...models.http_validation_error import HTTPValidationError
from ...models.mailbox_code import MailboxCode
from ...models.moving import Moving
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...types import Response


def _get_kwargs(
    code_string: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/code/{code_string}".format(
            code_string=quote(str(code_string), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied | None:
    if response.status_code == 200:
        response_200 = MailboxCode.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Authentication.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = NotFound.from_dict(response.json())

        return response_404

    if response.status_code == 410:
        response_410 = Moving.from_dict(response.json())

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
) -> Response[Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    code_string: str,
    *,
    client: AuthenticatedClient,
) -> Response[Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied]:
    """Get Code

     Get email related to a valid code

    Args:
        code_string (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied]
    """

    kwargs = _get_kwargs(
        code_string=code_string,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    code_string: str,
    *,
    client: AuthenticatedClient,
) -> Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied | None:
    """Get Code

     Get email related to a valid code

    Args:
        code_string (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied
    """

    return sync_detailed(
        code_string=code_string,
        client=client,
    ).parsed


async def asyncio_detailed(
    code_string: str,
    *,
    client: AuthenticatedClient,
) -> Response[Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied]:
    """Get Code

     Get email related to a valid code

    Args:
        code_string (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied]
    """

    kwargs = _get_kwargs(
        code_string=code_string,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    code_string: str,
    *,
    client: AuthenticatedClient,
) -> Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied | None:
    """Get Code

     Get email related to a valid code

    Args:
        code_string (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Authentication | HTTPValidationError | MailboxCode | Moving | NotFound | PermissionDenied
    """

    return (
        await asyncio_detailed(
            code_string=code_string,
            client=client,
        )
    ).parsed
