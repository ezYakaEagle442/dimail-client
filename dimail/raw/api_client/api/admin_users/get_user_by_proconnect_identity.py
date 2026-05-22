from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...models.user import User
from ...types import Response


def _get_kwargs(
    proconnect: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/identity/{proconnect}".format(
            proconnect=quote(str(proconnect), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | NotFound | PermissionDenied | User | None:
    if response.status_code == 200:
        response_200 = User.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = NotFound.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    proconnect: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]:
    """Get User By Identity

     Get the user associated to a pro-connect identity

    Args:
        proconnect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]
    """

    kwargs = _get_kwargs(
        proconnect=proconnect,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    proconnect: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | NotFound | PermissionDenied | User | None:
    """Get User By Identity

     Get the user associated to a pro-connect identity

    Args:
        proconnect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NotFound | PermissionDenied | User
    """

    return sync_detailed(
        proconnect=proconnect,
        client=client,
    ).parsed


async def asyncio_detailed(
    proconnect: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]:
    """Get User By Identity

     Get the user associated to a pro-connect identity

    Args:
        proconnect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NotFound | PermissionDenied | User]
    """

    kwargs = _get_kwargs(
        proconnect=proconnect,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    proconnect: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | NotFound | PermissionDenied | User | None:
    """Get User By Identity

     Get the user associated to a pro-connect identity

    Args:
        proconnect (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NotFound | PermissionDenied | User
    """

    return (
        await asyncio_detailed(
            proconnect=proconnect,
            client=client,
        )
    ).parsed
