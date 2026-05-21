from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MovingDkim")


@_attrs_define
class MovingDkim:
    """
    Attributes:
        selector (None | str):
        private (None | str):
        public (None | str):
    """

    selector: None | str
    private: None | str
    public: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        selector: None | str
        selector = self.selector

        private: None | str
        private = self.private

        public: None | str
        public = self.public

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "selector": selector,
                "private": private,
                "public": public,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_selector(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        selector = _parse_selector(d.pop("selector"))

        def _parse_private(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        private = _parse_private(d.pop("private"))

        def _parse_public(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        public = _parse_public(d.pop("public"))

        moving_dkim = cls(
            selector=selector,
            private=private,
            public=public,
        )

        moving_dkim.additional_properties = d
        return moving_dkim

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
