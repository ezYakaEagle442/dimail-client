from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VisibleResources")


@_attrs_define
class VisibleResources:
    """
    Attributes:
        aliases (list[str]):
        domains (list[str]):
        mailboxes (list[str]):
    """

    aliases: list[str]
    domains: list[str]
    mailboxes: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aliases = self.aliases

        domains = self.domains

        mailboxes = self.mailboxes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aliases": aliases,
                "domains": domains,
                "mailboxes": mailboxes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aliases = cast(list[str], d.pop("aliases"))

        domains = cast(list[str], d.pop("domains"))

        mailboxes = cast(list[str], d.pop("mailboxes"))

        visible_resources = cls(
            aliases=aliases,
            domains=domains,
            mailboxes=mailboxes,
        )

        visible_resources.additional_properties = d
        return visible_resources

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
