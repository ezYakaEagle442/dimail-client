from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.checked_context import CheckedContext
    from ..models.checked_contexts_schemas import CheckedContextsSchemas


T = TypeVar("T", bound="CheckedContexts")


@_attrs_define
class CheckedContexts:
    """
    Attributes:
        contexts (list[CheckedContext]):
        schemas (CheckedContextsSchemas):
    """

    contexts: list[CheckedContext]
    schemas: CheckedContextsSchemas
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contexts = []
        for contexts_item_data in self.contexts:
            contexts_item = contexts_item_data.to_dict()
            contexts.append(contexts_item)

        schemas = self.schemas.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contexts": contexts,
                "schemas": schemas,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.checked_context import CheckedContext
        from ..models.checked_contexts_schemas import CheckedContextsSchemas

        d = dict(src_dict)
        contexts = []
        _contexts = d.pop("contexts")
        for contexts_item_data in _contexts:
            contexts_item = CheckedContext.from_dict(contexts_item_data)

            contexts.append(contexts_item)

        schemas = CheckedContextsSchemas.from_dict(d.pop("schemas"))

        checked_contexts = cls(
            contexts=contexts,
            schemas=schemas,
        )

        checked_contexts.additional_properties = d
        return checked_contexts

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
