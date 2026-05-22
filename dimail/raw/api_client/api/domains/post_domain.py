from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conflict import Conflict
from ...models.create_domain import CreateDomain
from ...models.domain import Domain
from ...models.http_validation_error import HTTPValidationError
from ...models.permission_denied import PermissionDenied
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateDomain,
    no_check: str | Unset = "false",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["no_check"] = no_check

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/domains/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Conflict | Domain | HTTPValidationError | PermissionDenied | None:
    if response.status_code == 200:
        response_200 = Domain.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Domain.from_dict(response.json())

        return response_201

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = Conflict.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Conflict | Domain | HTTPValidationError | PermissionDenied]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDomain,
    no_check: str | Unset = "false",
) -> Response[Any | Conflict | Domain | HTTPValidationError | PermissionDenied]:
    """Create a domain

     Create a new domain

    Args:
        no_check (str | Unset):  Default: 'false'.
        body (CreateDomain): Domain creation request model. Quite the same as a Domain, but
            without the
            echnical attributes that will be provided internaly (test results, and so on).

            Should only be created by FastAPI as part of a POST request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Conflict | Domain | HTTPValidationError | PermissionDenied]
    """

    kwargs = _get_kwargs(
        body=body,
        no_check=no_check,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateDomain,
    no_check: str | Unset = "false",
) -> Any | Conflict | Domain | HTTPValidationError | PermissionDenied | None:
    """Create a domain

     Create a new domain

    Args:
        no_check (str | Unset):  Default: 'false'.
        body (CreateDomain): Domain creation request model. Quite the same as a Domain, but
            without the
            echnical attributes that will be provided internaly (test results, and so on).

            Should only be created by FastAPI as part of a POST request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Conflict | Domain | HTTPValidationError | PermissionDenied
    """

    return sync_detailed(
        client=client,
        body=body,
        no_check=no_check,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDomain,
    no_check: str | Unset = "false",
) -> Response[Any | Conflict | Domain | HTTPValidationError | PermissionDenied]:
    """Create a domain

     Create a new domain

    Args:
        no_check (str | Unset):  Default: 'false'.
        body (CreateDomain): Domain creation request model. Quite the same as a Domain, but
            without the
            echnical attributes that will be provided internaly (test results, and so on).

            Should only be created by FastAPI as part of a POST request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Conflict | Domain | HTTPValidationError | PermissionDenied]
    """

    kwargs = _get_kwargs(
        body=body,
        no_check=no_check,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateDomain,
    no_check: str | Unset = "false",
) -> Any | Conflict | Domain | HTTPValidationError | PermissionDenied | None:
    """Create a domain

     Create a new domain

    Args:
        no_check (str | Unset):  Default: 'false'.
        body (CreateDomain): Domain creation request model. Quite the same as a Domain, but
            without the
            echnical attributes that will be provided internaly (test results, and so on).

            Should only be created by FastAPI as part of a POST request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Conflict | Domain | HTTPValidationError | PermissionDenied
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            no_check=no_check,
        )
    ).parsed
