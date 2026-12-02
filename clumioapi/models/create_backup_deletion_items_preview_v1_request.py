#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='CreateBackupDeletionItemsPreviewV1Request')


@dataclasses.dataclass
class CreateBackupDeletionItemsPreviewV1Request:
    """Implementation of the 'CreateBackupDeletionItemsPreviewV1Request' model.

    Attributes:
        ItemIds:
            The backup deletion items to preview. required when should_preview_all is
            false, and must be omitted when it is true.

        ShouldPreviewAll:
            Set to true to preview every item under the specified backup deletion id.
            set to false to preview only the items listed in item_ids.

    """

    ItemIds: Sequence[str] | None = None
    ShouldPreviewAll: bool | None = None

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
        val = dictionary.get('item_ids', None)
        val_item_ids = val

        val = dictionary.get('should_preview_all', None)
        val_should_preview_all = val

        # Return an object of this model
        return cls(
            val_item_ids,
            val_should_preview_all,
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
