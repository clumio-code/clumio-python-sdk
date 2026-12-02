#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import document_db_restore_source as document_db_restore_source_
from clumioapi.models import document_db_restore_target as document_db_restore_target_
import requests

T = TypeVar('T', bound='RestoreAwsDocumentdbV1Request')


@dataclasses.dataclass
class RestoreAwsDocumentdbV1Request:
    """Implementation of the 'RestoreAwsDocumentdbV1Request' model.

    Attributes:
        Source:
            The documentdb backup or snapshot to be restored.  only one of these fields
            should be set.

        Target:
            The configuration of the documentdb cluster to be restored.

    """

    Source: document_db_restore_source_.DocumentDBRestoreSource | None = None
    Target: document_db_restore_target_.DocumentDBRestoreTarget | None = None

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
        val = dictionary.get('source', None)
        val_source = document_db_restore_source_.DocumentDBRestoreSource.from_dictionary(val)

        val = dictionary.get('target', None)
        val_target = document_db_restore_target_.DocumentDBRestoreTarget.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_source,
            val_target,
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
