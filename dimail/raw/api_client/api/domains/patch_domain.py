from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.domain import Domain
from ...models.http_validation_error import HTTPValidationError
from ...models.moving import Moving
from ...models.not_found import NotFound
from ...models.permission_denied import PermissionDenied
from ...models.precondition_failed import PreconditionFailed
from ...models.update_domain import UpdateDomain
from ...types import Response


def _get_kwargs(
    domain_name: str,
    *,
    body: UpdateDomain,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/domains/{domain_name}".format(
            domain_name=quote(str(domain_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed | None:
    if response.status_code == 200:
        response_200 = Domain.from_dict(response.json())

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

    if response.status_code == 418:
        response_418 = PreconditionFailed.from_dict(response.json())

        return response_418

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    domain_name: str,
    *,
    client: AuthenticatedClient,
    body: UpdateDomain,
) -> Response[Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed]:
    """Update a domain

     Update a domain by name

    Args:
        domain_name (str):
        body (UpdateDomain):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    domain_name: str,
    *,
    client: AuthenticatedClient,
    body: UpdateDomain,
) -> Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed | None:
    """Update a domain

     Update a domain by name

    Args:
        domain_name (str):
        body (UpdateDomain):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed
    """

    return sync_detailed(
        domain_name=domain_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    domain_name: str,
    *,
    client: AuthenticatedClient,
    body: UpdateDomain,
) -> Response[Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed]:
    """Update a domain

     Update a domain by name

    Args:
        domain_name (str):
        body (UpdateDomain):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    domain_name: str,
    *,
    client: AuthenticatedClient,
    body: UpdateDomain,
) -> Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed | None:
    """Update a domain

     Update a domain by name

    Args:
        domain_name (str):
        body (UpdateDomain):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Domain | HTTPValidationError | Moving | NotFound | PermissionDenied | PreconditionFailed
    """

    return (
        await asyncio_detailed(
            domain_name=domain_name,
            client=client,
            body=body,
        )
    ).parsed
