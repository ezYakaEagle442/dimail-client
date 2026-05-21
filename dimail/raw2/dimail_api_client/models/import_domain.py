from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.moving_alias import MovingAlias
    from ..models.moving_dkim import MovingDkim
    from ..models.moving_mailbox import MovingMailbox
    from ..models.moving_sender import MovingSender


T = TypeVar("T", bound="ImportDomain")


@_attrs_define
class ImportDomain:
    """
    Attributes:
        moving_from (str):
        moving_mailboxes (list[MovingMailbox]):
        moving_aliases (list[MovingAlias]):
        moving_senders (list[MovingSender]):
        moving_dkim (MovingDkim | None):
    """

    moving_from: str
    moving_mailboxes: list[MovingMailbox]
    moving_aliases: list[MovingAlias]
    moving_senders: list[MovingSender]
    moving_dkim: MovingDkim | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.moving_dkim import MovingDkim

        moving_from = self.moving_from

        moving_mailboxes = []
        for moving_mailboxes_item_data in self.moving_mailboxes:
            moving_mailboxes_item = moving_mailboxes_item_data.to_dict()
            moving_mailboxes.append(moving_mailboxes_item)

        moving_aliases = []
        for moving_aliases_item_data in self.moving_aliases:
            moving_aliases_item = moving_aliases_item_data.to_dict()
            moving_aliases.append(moving_aliases_item)

        moving_senders = []
        for moving_senders_item_data in self.moving_senders:
            moving_senders_item = moving_senders_item_data.to_dict()
            moving_senders.append(moving_senders_item)

        moving_dkim: dict[str, Any] | None
        if isinstance(self.moving_dkim, MovingDkim):
            moving_dkim = self.moving_dkim.to_dict()
        else:
            moving_dkim = self.moving_dkim

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "moving_from": moving_from,
                "moving_mailboxes": moving_mailboxes,
                "moving_aliases": moving_aliases,
                "moving_senders": moving_senders,
                "moving_dkim": moving_dkim,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.moving_alias import MovingAlias
        from ..models.moving_dkim import MovingDkim
        from ..models.moving_mailbox import MovingMailbox
        from ..models.moving_sender import MovingSender

        d = dict(src_dict)
        moving_from = d.pop("moving_from")

        moving_mailboxes = []
        _moving_mailboxes = d.pop("moving_mailboxes")
        for moving_mailboxes_item_data in _moving_mailboxes:
            moving_mailboxes_item = MovingMailbox.from_dict(moving_mailboxes_item_data)

            moving_mailboxes.append(moving_mailboxes_item)

        moving_aliases = []
        _moving_aliases = d.pop("moving_aliases")
        for moving_aliases_item_data in _moving_aliases:
            moving_aliases_item = MovingAlias.from_dict(moving_aliases_item_data)

            moving_aliases.append(moving_aliases_item)

        moving_senders = []
        _moving_senders = d.pop("moving_senders")
        for moving_senders_item_data in _moving_senders:
            moving_senders_item = MovingSender.from_dict(moving_senders_item_data)

            moving_senders.append(moving_senders_item)

        def _parse_moving_dkim(data: object) -> MovingDkim | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                moving_dkim_type_0 = MovingDkim.from_dict(data)

                return moving_dkim_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MovingDkim | None, data)

        moving_dkim = _parse_moving_dkim(d.pop("moving_dkim"))

        import_domain = cls(
            moving_from=moving_from,
            moving_mailboxes=moving_mailboxes,
            moving_aliases=moving_aliases,
            moving_senders=moving_senders,
            moving_dkim=moving_dkim,
        )

        import_domain.additional_properties = d
        return import_domain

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
