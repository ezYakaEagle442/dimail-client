from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateUser")


@_attrs_define
class CreateUser:
    """CreateUser model.

    Attributes:
        name (str): User name.
        password (str): User password.
        is_admin (bool): Admin flag.
        perms (list[str]): Global perms to give to that user
        acls (list[str]): ACLs to give to that user
        identites (list[tr]): Identities that are associated to that user

    Example:
        >>> user = CreateUser(name="user", password="password", is_admin=False)
        >>> print(user.name)

        Attributes:
            name (str):
            password (str):
            is_admin (bool):
            perms (list[str]):
            acls (list[str] | Unset):
            identities (list[str] | Unset):
    """

    name: str
    password: str
    is_admin: bool
    perms: list[str]
    acls: list[str] | Unset = UNSET
    identities: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        password = self.password

        is_admin = self.is_admin

        perms = self.perms

        acls: list[str] | Unset = UNSET
        if not isinstance(self.acls, Unset):
            acls = self.acls

        identities: list[str] | Unset = UNSET
        if not isinstance(self.identities, Unset):
            identities = self.identities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "password": password,
                "is_admin": is_admin,
                "perms": perms,
            }
        )
        if acls is not UNSET:
            field_dict["acls"] = acls
        if identities is not UNSET:
            field_dict["identities"] = identities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        password = d.pop("password")

        is_admin = d.pop("is_admin")

        perms = cast(list[str], d.pop("perms"))

        acls = cast(list[str], d.pop("acls", UNSET))

        identities = cast(list[str], d.pop("identities", UNSET))

        create_user = cls(
            name=name,
            password=password,
            is_admin=is_admin,
            perms=perms,
            acls=acls,
            identities=identities,
        )

        create_user.additional_properties = d
        return create_user

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
