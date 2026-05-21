from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_mailbox_extra_ox import UpdateMailboxExtraOx
    from ..models.update_mailbox_extra_schedule import UpdateMailboxExtraSchedule


T = TypeVar("T", bound="UpdateMailboxExtra")


@_attrs_define
class UpdateMailboxExtra:
    """
    Attributes:
        ox (None | Unset | UpdateMailboxExtraOx):
        schedule (None | Unset | UpdateMailboxExtraSchedule):
    """

    ox: None | Unset | UpdateMailboxExtraOx = UNSET
    schedule: None | Unset | UpdateMailboxExtraSchedule = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_mailbox_extra_ox import UpdateMailboxExtraOx
        from ..models.update_mailbox_extra_schedule import UpdateMailboxExtraSchedule

        ox: dict[str, Any] | None | Unset
        if isinstance(self.ox, Unset):
            ox = UNSET
        elif isinstance(self.ox, UpdateMailboxExtraOx):
            ox = self.ox.to_dict()
        else:
            ox = self.ox

        schedule: dict[str, Any] | None | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        elif isinstance(self.schedule, UpdateMailboxExtraSchedule):
            schedule = self.schedule.to_dict()
        else:
            schedule = self.schedule

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ox is not UNSET:
            field_dict["ox"] = ox
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_mailbox_extra_ox import UpdateMailboxExtraOx
        from ..models.update_mailbox_extra_schedule import UpdateMailboxExtraSchedule

        d = dict(src_dict)

        def _parse_ox(data: object) -> None | Unset | UpdateMailboxExtraOx:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ox_type_0 = UpdateMailboxExtraOx.from_dict(data)

                return ox_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateMailboxExtraOx, data)

        ox = _parse_ox(d.pop("ox", UNSET))

        def _parse_schedule(data: object) -> None | Unset | UpdateMailboxExtraSchedule:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schedule_type_0 = UpdateMailboxExtraSchedule.from_dict(data)

                return schedule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateMailboxExtraSchedule, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        update_mailbox_extra = cls(
            ox=ox,
            schedule=schedule,
        )

        update_mailbox_extra.additional_properties = d
        return update_mailbox_extra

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
