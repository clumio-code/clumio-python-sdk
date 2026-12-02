#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import \
    create_backup_purge_response_links as create_backup_purge_response_links_
import requests

T = TypeVar('T', bound='CreateBackupPurgeResponse')


@dataclasses.dataclass
class CreateBackupPurgeResponse:
    """Implementation of the 'CreateBackupPurgeResponse' model.

    Attributes:
        Links:
            Urls to pages related to the resource.

        CreatedByUserEmail:
            Email of the clumio user who created the backup deletion request.

        DeletionStatus:
            Deletion status for the created backup deletion.

        Id:
            Id for the created backup deletion.

        Name:
            Name for the created backup deletion.

        SignatureStatus:
            The signature status of the backup deletion request.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Links': '_links',
    }

    Links: create_backup_purge_response_links_.CreateBackupPurgeResponseLinks | None = None
    CreatedByUserEmail: str | None = None
    DeletionStatus: str | None = None
    Id: str | None = None
    Name: str | None = None
    SignatureStatus: str | None = None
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
        val = dictionary.get('_links', None)
        val_links = (
            create_backup_purge_response_links_.CreateBackupPurgeResponseLinks.from_dictionary(val)
        )

        val = dictionary.get('created_by_user_email', None)
        val_created_by_user_email = val

        val = dictionary.get('deletion_status', None)
        val_deletion_status = val

        val = dictionary.get('id', None)
        val_id = val

        val = dictionary.get('name', None)
        val_name = val

        val = dictionary.get('signature_status', None)
        val_signature_status = val

        # Return an object of this model
        return cls(
            val_links,
            val_created_by_user_email,
            val_deletion_status,
            val_id,
            val_name,
            val_signature_status,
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
