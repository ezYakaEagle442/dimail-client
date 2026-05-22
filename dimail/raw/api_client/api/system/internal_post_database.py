from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.permission_denied import PermissionDenied
from ...models.schema_name import SchemaName
from ...types import Response


def _get_kwargs(
    db_name: str,
    schema_name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/system/database/{db_name}/{schema_name}".format(
            db_name=quote(str(db_name), safe=""),
            schema_name=quote(str(schema_name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | PermissionDenied | SchemaName | None:
    if response.status_code == 200:
        response_200 = SchemaName.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PermissionDenied.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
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
) -> Response[Any | HTTPValidationError | PermissionDenied | SchemaName]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    db_name: str,
    schema_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | PermissionDenied | SchemaName]:
    """Post Database

     Internal use only. Created a new database.

    Args:
        db_name (str):
        schema_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | PermissionDenied | SchemaName]
    """

    kwargs = _get_kwargs(
        db_name=db_name,
        schema_name=schema_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    db_name: str,
    schema_name: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | PermissionDenied | SchemaName | None:
    """Post Database

     Internal use only. Created a new database.

    Args:
        db_name (str):
        schema_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | PermissionDenied | SchemaName
    """

    return sync_detailed(
        db_name=db_name,
        schema_name=schema_name,
        client=client,
    ).parsed


async def asyncio_detailed(
    db_name: str,
    schema_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | HTTPValidationError | PermissionDenied | SchemaName]:
    """Post Database

     Internal use only. Created a new database.

    Args:
        db_name (str):
        schema_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError | PermissionDenied | SchemaName]
    """

    kwargs = _get_kwargs(
        db_name=db_name,
        schema_name=schema_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    db_name: str,
    schema_name: str,
    *,
    client: AuthenticatedClient,
) -> Any | HTTPValidationError | PermissionDenied | SchemaName | None:
    """Post Database

     Internal use only. Created a new database.

    Args:
        db_name (str):
        schema_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError | PermissionDenied | SchemaName
    """

    return (
        await asyncio_detailed(
            db_name=db_name,
            schema_name=schema_name,
            client=client,
        )
    ).parsed
