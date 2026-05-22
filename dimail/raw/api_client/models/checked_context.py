from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.context_status import ContextStatus

T = TypeVar("T", bound="CheckedContext")


@_attrs_define
class CheckedContext:
    """
    Attributes:
        cid (int):
        name (str):
        schema_name (str):
        domains (list[str]):
        status (ContextStatus):
        comment (list[str]):
    """

    cid: int
    name: str
    schema_name: str
    domains: list[str]
    status: ContextStatus
    comment: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        name = self.name

        schema_name = self.schema_name

        domains = self.domains

        status = self.status.value

        comment = self.comment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cid": cid,
                "name": name,
                "schema_name": schema_name,
                "domains": domains,
                "status": status,
                "comment": comment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cid = d.pop("cid")

        name = d.pop("name")

        schema_name = d.pop("schema_name")

        domains = cast(list[str], d.pop("domains"))

        status = ContextStatus(d.pop("status"))

        comment = cast(list[str], d.pop("comment"))

        checked_context = cls(
            cid=cid,
            name=name,
            schema_name=schema_name,
            domains=domains,
            status=status,
            comment=comment,
        )

        checked_context.additional_properties = d
        return checked_context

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
