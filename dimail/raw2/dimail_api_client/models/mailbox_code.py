from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MailboxCode")


@_attrs_define
class MailboxCode:
    """Contains a generated code with its actual parameters


    Attributes:
        email (str):
        code (str):
        expires_at (int | None):
        expires_in (int | None):
        maxuse (int | None):
        nbuse (int):
    """

    email: str
    code: str
    expires_at: int | None
    expires_in: int | None
    maxuse: int | None
    nbuse: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        code = self.code

        expires_at: int | None
        expires_at = self.expires_at

        expires_in: int | None
        expires_in = self.expires_in

        maxuse: int | None
        maxuse = self.maxuse

        nbuse = self.nbuse

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "code": code,
                "expires_at": expires_at,
                "expires_in": expires_in,
                "maxuse": maxuse,
                "nbuse": nbuse,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        code = d.pop("code")

        def _parse_expires_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        def _parse_expires_in(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expires_in = _parse_expires_in(d.pop("expires_in"))

        def _parse_maxuse(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        maxuse = _parse_maxuse(d.pop("maxuse"))

        nbuse = d.pop("nbuse")

        mailbox_code = cls(
            email=email,
            code=code,
            expires_at=expires_at,
            expires_in=expires_in,
            maxuse=maxuse,
            nbuse=nbuse,
        )

        mailbox_code.additional_properties = d
        return mailbox_code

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
