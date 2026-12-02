#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
from clumioapi.models import \
    create_backup_purge_items_preview_response_links as \
    create_backup_purge_items_preview_response_links_
from clumioapi.models import item_preview_task as item_preview_task_
import requests

T = TypeVar('T', bound='CreateBackupPurgeItemsPreviewResponse')


@dataclasses.dataclass
class CreateBackupPurgeItemsPreviewResponse:
    """Implementation of the 'CreateBackupPurgeItemsPreviewResponse' model.

    Attributes:
        Links:
            Urls to pages related to the resource.

        PreviewTasks:
            The preview tasks created, one per backup deletion item.

        TotalCount:
            The total number of backup deletion items previewed.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'Links': '_links',
    }

    Links: (
        create_backup_purge_items_preview_response_links_.CreateBackupPurgeItemsPreviewResponseLinks
        | None
    ) = None
    PreviewTasks: Sequence[item_preview_task_.ItemPreviewTask] | None = None
    TotalCount: int | None = None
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
        val_links = create_backup_purge_items_preview_response_links_.CreateBackupPurgeItemsPreviewResponseLinks.from_dictionary(
            val
        )

        val = dictionary.get('preview_tasks', None)

        val_preview_tasks = []
        if val:
            for value in val:
                val_preview_tasks.append(item_preview_task_.ItemPreviewTask.from_dictionary(value))

        val = dictionary.get('total_count', None)
        val_total_count = val

        # Return an object of this model
        return cls(
            val_links,
            val_preview_tasks,
            val_total_count,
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
