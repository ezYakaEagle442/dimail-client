from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Alias")


@_attrs_define
class Alias:
    """
    Attributes:
        username (str):
        domain (str):
        destination (str):
        allow_to_send (bool | None | Unset):
    """

    username: str
    domain: str
    destination: str
    allow_to_send: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        domain = self.domain

        destination = self.destination

        allow_to_send: bool | None | Unset
        if isinstance(self.allow_to_send, Unset):
            allow_to_send = UNSET
        else:
            allow_to_send = self.allow_to_send

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "username": username,
                "domain": domain,
                "destination": destination,
            }
        )
        if allow_to_send is not UNSET:
            field_dict["allow_to_send"] = allow_to_send

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        username = d.pop("username")

        domain = d.pop("domain")

        destination = d.pop("destination")

        def _parse_allow_to_send(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_to_send = _parse_allow_to_send(d.pop("allow_to_send", UNSET))

        alias = cls(
            username=username,
            domain=domain,
            destination=destination,
            allow_to_send=allow_to_send,
        )

        alias.additional_properties = d
        return alias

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
