from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mailbox_extra_ox import MailboxExtraOx
    from ..models.mailbox_extra_schedule import MailboxExtraSchedule


T = TypeVar("T", bound="MailboxExtra")


@_attrs_define
class MailboxExtra:
    """
    Attributes:
        ox (MailboxExtraOx | None | Unset):
        schedule (MailboxExtraSchedule | None | Unset):
    """

    ox: MailboxExtraOx | None | Unset = UNSET
    schedule: MailboxExtraSchedule | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mailbox_extra_ox import MailboxExtraOx
        from ..models.mailbox_extra_schedule import MailboxExtraSchedule

        ox: dict[str, Any] | None | Unset
        if isinstance(self.ox, Unset):
            ox = UNSET
        elif isinstance(self.ox, MailboxExtraOx):
            ox = self.ox.to_dict()
        else:
            ox = self.ox

        schedule: dict[str, Any] | None | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        elif isinstance(self.schedule, MailboxExtraSchedule):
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
        from ..models.mailbox_extra_ox import MailboxExtraOx
        from ..models.mailbox_extra_schedule import MailboxExtraSchedule

        d = dict(src_dict)

        def _parse_ox(data: object) -> MailboxExtraOx | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ox_type_0 = MailboxExtraOx.from_dict(data)

                return ox_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MailboxExtraOx | None | Unset, data)

        ox = _parse_ox(d.pop("ox", UNSET))

        def _parse_schedule(data: object) -> MailboxExtraSchedule | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schedule_type_0 = MailboxExtraSchedule.from_dict(data)

                return schedule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MailboxExtraSchedule | None | Unset, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        mailbox_extra = cls(
            ox=ox,
            schedule=schedule,
        )

        mailbox_extra.additional_properties = d
        return mailbox_extra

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
