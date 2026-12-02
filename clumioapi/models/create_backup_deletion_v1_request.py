#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import approver as approver_
import requests

T = TypeVar('T', bound='CreateBackupDeletionV1Request')


@dataclasses.dataclass
class CreateBackupDeletionV1Request:
    """Implementation of the 'CreateBackupDeletionV1Request' model.

    Attributes:
        AdditionalApprovers:
            The approver who must sign the request in addition to the requestor. exactly one
            approver is required. their email must differ from the requestor's and must
            belong to the same domain as the calling user's registered email.

        Name:
            The name of backup deletion request.

        RequestorEmail:
            The email of the backup deletion requestor, which receives the signature
            request.
            defaults to and must match the calling user's registered email, unless clumio
            has
            enabled custom requestor details for the organization, in which case any address
            in the same domain is accepted. must be sent together with requestor_name.

        RequestorJobTitle:
            The job title of backup deletion requestor. any free-form text.

        RequestorName:
            The name of the backup deletion requestor. defaults to the calling user's name
            in clumio, and must match it unless clumio has enabled custom requestor details
            for the organization. must be sent together with requestor_email, except when
            the calling user has no name recorded in clumio, where it is required on its
            own.

    """

    AdditionalApprovers: Sequence[approver_.Approver] | None = None
    Name: str | None = None
    RequestorEmail: str | None = None
    RequestorJobTitle: str | None = None
    RequestorName: str | None = None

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
        val = dictionary.get('additional_approvers', None)

        val_additional_approvers = []
        if val:
            for value in val:
                val_additional_approvers.append(approver_.Approver.from_dictionary(value))

        val = dictionary.get('name', None)
        val_name = val

        val = dictionary.get('requestor_email', None)
        val_requestor_email = val

        val = dictionary.get('requestor_job_title', None)
        val_requestor_job_title = val

        val = dictionary.get('requestor_name', None)
        val_requestor_name = val

        # Return an object of this model
        return cls(
            val_additional_approvers,
            val_name,
            val_requestor_email,
            val_requestor_job_title,
            val_requestor_name,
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
