from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TechDomain")


@_attrs_define
class TechDomain:
    """TechDomain model.

    Attributes:
        tech_name (str): the tech domain name.
        host_name (str): the host domain name.

        Attributes:
            tech_name (str):
            host_name (str):
    """

    tech_name: str
    host_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tech_name = self.tech_name

        host_name = self.host_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tech_name": tech_name,
                "host_name": host_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tech_name = d.pop("tech_name")

        host_name = d.pop("host_name")

        tech_domain = cls(
            tech_name=tech_name,
            host_name=host_name,
        )

        tech_domain.additional_properties = d
        return tech_domain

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
