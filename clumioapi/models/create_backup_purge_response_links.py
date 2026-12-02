#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import hateoas_link as hateoas_link_
from clumioapi.models import hateoas_self_link as hateoas_self_link_
import requests

T = TypeVar('T', bound='CreateBackupPurgeResponseLinks')


@dataclasses.dataclass
class CreateBackupPurgeResponseLinks:
    """Implementation of the 'CreateBackupPurgeResponseLinks' model.

    URLs to pages related to the resource.

    Attributes:
        Self:
            The hateoas link to this resource.

        CreateBackupDeletion:
            A resource-specific hateoas link.

        DeleteBackupDeletion:
            A resource-specific hateoas link.

        ListBackupDeletions:
            A resource-specific hateoas link.

        ReadBackupDeletion:
            A resource-specific hateoas link.

        UpdateBackupDeletion:
            A resource-specific hateoas link.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Self': '_self',
        'CreateBackupDeletion': 'create-backup-deletion',
        'DeleteBackupDeletion': 'delete-backup-deletion',
        'ListBackupDeletions': 'list-backup-deletions',
        'ReadBackupDeletion': 'read-backup-deletion',
        'UpdateBackupDeletion': 'update-backup-deletion',
    }

    Self: hateoas_self_link_.HateoasSelfLink | None = None
    CreateBackupDeletion: hateoas_link_.HateoasLink | None = None
    DeleteBackupDeletion: hateoas_link_.HateoasLink | None = None
    ListBackupDeletions: hateoas_link_.HateoasLink | None = None
    ReadBackupDeletion: hateoas_link_.HateoasLink | None = None
    UpdateBackupDeletion: hateoas_link_.HateoasLink | None = None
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
        val = dictionary.get('_self', None)
        val_self = hateoas_self_link_.HateoasSelfLink.from_dictionary(val)

        val = dictionary.get('create-backup-deletion', None)
        val_create_backup_deletion = hateoas_link_.HateoasLink.from_dictionary(val)

        val = dictionary.get('delete-backup-deletion', None)
        val_delete_backup_deletion = hateoas_link_.HateoasLink.from_dictionary(val)

        val = dictionary.get('list-backup-deletions', None)
        val_list_backup_deletions = hateoas_link_.HateoasLink.from_dictionary(val)

        val = dictionary.get('read-backup-deletion', None)
        val_read_backup_deletion = hateoas_link_.HateoasLink.from_dictionary(val)

        val = dictionary.get('update-backup-deletion', None)
        val_update_backup_deletion = hateoas_link_.HateoasLink.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_self,
            val_create_backup_deletion,
            val_delete_backup_deletion,
            val_list_backup_deletions,
            val_read_backup_deletion,
            val_update_backup_deletion,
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
