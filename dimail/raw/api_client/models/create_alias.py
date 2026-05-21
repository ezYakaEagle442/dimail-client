from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAlias")


@_attrs_define
class CreateAlias:
    """
    Attributes:
        user_name (str):
        destination (str):
        allow_to_send (bool | None | Unset):
        description (None | str | Unset):
    """

    user_name: str
    destination: str
    allow_to_send: bool | None | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_name = self.user_name

        destination = self.destination

        allow_to_send: bool | None | Unset
        if isinstance(self.allow_to_send, Unset):
            allow_to_send = UNSET
        else:
            allow_to_send = self.allow_to_send

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_name": user_name,
                "destination": destination,
            }
        )
        if allow_to_send is not UNSET:
            field_dict["allow_to_send"] = allow_to_send
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_name = d.pop("user_name")

        destination = d.pop("destination")

        def _parse_allow_to_send(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_to_send = _parse_allow_to_send(d.pop("allow_to_send", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        create_alias = cls(
            user_name=user_name,
            destination=destination,
            allow_to_send=allow_to_send,
            description=description,
        )

        create_alias.additional_properties = d
        return create_alias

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
