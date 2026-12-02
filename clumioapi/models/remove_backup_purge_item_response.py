#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import \
    remove_backup_purge_item_response_links as remove_backup_purge_item_response_links_
from clumioapi.models import \
    remove_backup_purge_items_response_embedded as remove_backup_purge_items_response_embedded_
import requests

T = TypeVar('T', bound='RemoveBackupPurgeItemResponse')


@dataclasses.dataclass
class RemoveBackupPurgeItemResponse:
    """Implementation of the 'RemoveBackupPurgeItemResponse' model.

    Attributes:
        Embedded:
            Embedded responses related to the resource.

        Links:
            Urls to pages related to the resource.

        BackupDeletionId:
            Id for the created backup deletion.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Embedded': '_embedded',
        'Links': '_links',
    }

    Embedded: (
        remove_backup_purge_items_response_embedded_.RemoveBackupPurgeItemsResponseEmbedded | None
    ) = None
    Links: remove_backup_purge_item_response_links_.RemoveBackupPurgeItemResponseLinks | None = None
    BackupDeletionId: str | None = None
    raw_response: Optional[requests.Response] = None

    def dict(self) -> Dict[str, Any]:
        """Returns the dictionary representation of the model."""
        return api_helper.to_dictionary(self)

    @overload
    @classmethod
    def from_dictionary(
        cls: type[T],
        dictionary: Mapping[str, Any],
    ) -> T: ...
    @overload
    @classmethod
    def from_dictionary(
        cls: type[T],
        dictionary: None = None,
    ) -> None: ...

    @classmethod
    def from_dictionary(
        cls: type[T],
        dictionary: Optional[Mapping[str, Any]] = None,
    ) -> T | None:
        """Creates an instance of this model from a dictionary

        Args:
            dictionary: A dictionary representation of the object as obtained
                from the deserialization of the server's response. The keys
                MUST match property names in the API description.

        Returns:
            object: An instance of this structure class.
        """
        if not dictionary:
            return None
        # Extract variables from the dictionary
        val = dictionary.get('_embedded', None)
        val_embedded = remove_backup_purge_items_response_embedded_.RemoveBackupPurgeItemsResponseEmbedded.from_dictionary(
            val
        )

        val = dictionary.get('_links', None)
        val_links = remove_backup_purge_item_response_links_.RemoveBackupPurgeItemResponseLinks.from_dictionary(
            val
        )

        val = dictionary.get('backup_deletion_id', None)
        val_backup_deletion_id = val

        # Return an object of this model
        return cls(
            val_embedded,
            val_links,
            val_backup_deletion_id,
        )

    @classmethod
    def from_response(
        cls: type[T],
        response: requests.Response,
    ) -> T:
        """Creates an instance of this model from a response object.

        Args:
            response: The response object from which the model is to be created.

        Returns:
            object: An instance of this structure class.
        """
        model_instance = cls.from_dictionary(response.json())
        model_instance.raw_response = response
        return model_instance
