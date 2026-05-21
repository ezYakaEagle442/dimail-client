from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="User")


@_attrs_define
class User:
    """User model.

    Attributes:
        name (str): User name.
        is_admin (bool): Admin flag.
        uuid (uuid.UUID): User UUID.
        perms (list[str]): The global perms for that user.
        acls (list[str]): The ACLs for that user (each in the form of <scope>:<target>)
        identites (list[str]): The identities for that user

        Attributes:
            name (str):
            is_admin (bool):
            uuid (UUID):
            perms (list[str]):
            acls (list[str]):
            identities (list[str]):
    """

    name: str
    is_admin: bool
    uuid: UUID
    perms: list[str]
    acls: list[str]
    identities: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        is_admin = self.is_admin

        uuid = str(self.uuid)

        perms = self.perms

        acls = self.acls

        identities = self.identities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "is_admin": is_admin,
                "uuid": uuid,
                "perms": perms,
                "acls": acls,
                "identities": identities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        is_admin = d.pop("is_admin")

        uuid = UUID(d.pop("uuid"))

        perms = cast(list[str], d.pop("perms"))

        acls = cast(list[str], d.pop("acls"))

        identities = cast(list[str], d.pop("identities"))

        user = cls(
            name=name,
            is_admin=is_admin,
            uuid=uuid,
            perms=perms,
            acls=acls,
            identities=identities,
        )

        user.additional_properties = d
        return user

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
