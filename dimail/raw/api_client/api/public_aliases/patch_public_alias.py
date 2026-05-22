from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.moving import Moving
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...models.pub_alias import PubAlias
from ...models.update_pub_alias import UpdatePubAlias
from ...types import Response


def _get_kwargs(
    user_name: str,
    domain_name: str,
    destination: str,
    *,
    body: UpdatePubAlias,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/aliases/{user_name}@{domain_name}/{destination}".format(
            user_name=quote(str(user_name), safe=""),
            domain_name=quote(str(domain_name), safe=""),
            destination=quote(str(destination), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias | None:
    if response.status_code == 200:
        response_200 = PubAlias.from_dict(response.json())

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
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_name: str,
    domain_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePubAlias,
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias]:
    """Patch Alias

     Change the description of a public alias

    Args:
        user_name (str):
        domain_name (str):
        destination (str):
        body (UpdatePubAlias):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias]
    """

    kwargs = _get_kwargs(
        user_name=user_name,
        domain_name=domain_name,
        destination=destination,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_name: str,
    domain_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePubAlias,
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias | None:
    """Patch Alias

     Change the description of a public alias

    Args:
        user_name (str):
        domain_name (str):
        destination (str):
        body (UpdatePubAlias):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias
    """

    return sync_detailed(
        user_name=user_name,
        domain_name=domain_name,
        destination=destination,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user_name: str,
    domain_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePubAlias,
) -> Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias]:
    """Patch Alias

     Change the description of a public alias

    Args:
        user_name (str):
        domain_name (str):
        destination (str):
        body (UpdatePubAlias):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias]
    """

    kwargs = _get_kwargs(
        user_name=user_name,
        domain_name=domain_name,
        destination=destination,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_name: str,
    domain_name: str,
    destination: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePubAlias,
) -> Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias | None:
    """Patch Alias

     Change the description of a public alias

    Args:
        user_name (str):
        domain_name (str):
        destination (str):
        body (UpdatePubAlias):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | Moving | NotFound | PermissionDenied | PubAlias
    """

    return (
        await asyncio_detailed(
            user_name=user_name,
            domain_name=domain_name,
            destination=destination,
            client=client,
            body=body,
        )
    ).parsed
