#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='BackupPurgeApprover')


@dataclasses.dataclass
class BackupPurgeApprover:
    """Implementation of the 'BackupPurgeApprover' model.

    BackupPurgeApprover denotes the Approver structure for Backup Deletion request

    Attributes:
        Email:
            The email of the approver for backup deletion request.

        IsRequestor:
            If true this approver is the requestor for the backup deletion request.

        JobTitle:
            The job title of the approver for backup deletion request.

        Name:
            The name of the approver for backup deletion request.

    """

    Email: str | None = None
    IsRequestor: bool | None = None
    JobTitle: str | None = None
    Name: str | None = None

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
        val = dictionary.get('email', None)
        val_email = val

        val = dictionary.get('is_requestor', None)
        val_is_requestor = val

        val = dictionary.get('job_title', None)
        val_job_title = val

        val = dictionary.get('name', None)
        val_name = val

        # Return an object of this model
        return cls(
            val_email,
            val_is_requestor,
            val_job_title,
            val_name,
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
        return model_instance
