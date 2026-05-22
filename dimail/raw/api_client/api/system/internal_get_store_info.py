from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...models.store_info import StoreInfo
from ...types import Response


def _get_kwargs(
    store_name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/system/store_info/{store_name}".format(
            store_name=quote(str(store_name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo | None:
    if response.status_code == 200:
        response_200 = StoreInfo.from_dict(response.json())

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
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    store_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo]:
    """Get Store Info

     Internal use only. Gives some technical informations about an imap_store

    Args:
        store_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo]
    """

    kwargs = _get_kwargs(
        store_name=store_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    store_name: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo | None:
    """Get Store Info

     Internal use only. Gives some technical informations about an imap_store

    Args:
        store_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo
    """

    return sync_detailed(
        store_name=store_name,
        client=client,
    ).parsed


async def asyncio_detailed(
    store_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo]:
    """Get Store Info

     Internal use only. Gives some technical informations about an imap_store

    Args:
        store_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo]
    """

    kwargs = _get_kwargs(
        store_name=store_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    store_name: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo | None:
    """Get Store Info

     Internal use only. Gives some technical informations about an imap_store

    Args:
        store_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | NotFound | PermissionDenied | StoreInfo
    """

    return (
        await asyncio_detailed(
            store_name=store_name,
            client=client,
        )
    ).parsed
