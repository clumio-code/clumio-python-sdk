#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import \
    neptune_restore_source_air_gap_options as neptune_restore_source_air_gap_options_
from clumioapi.models import \
    neptune_restore_source_pitr_options as neptune_restore_source_pitr_options_
import requests

T = TypeVar('T', bound='NeptuneRestoreSource')


@dataclasses.dataclass
class NeptuneRestoreSource:
    """Implementation of the 'NeptuneRestoreSource' model.

    The Neptune backup or snapshot to be restored.  Only one of these fields should
    be set.

    Attributes:
        Backup:
            The parameters for initiating a neptune restore from a backup.

        Snapshot:
            The parameters for initiating a neptune restore from a snapshot.

    """

    Backup: neptune_restore_source_air_gap_options_.NeptuneRestoreSourceAirGapOptions | None = None
    Snapshot: neptune_restore_source_pitr_options_.NeptuneRestoreSourcePitrOptions | None = None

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
        val = dictionary.get('backup', None)
        val_backup = neptune_restore_source_air_gap_options_.NeptuneRestoreSourceAirGapOptions.from_dictionary(
            val
        )

        val = dictionary.get('snapshot', None)
        val_snapshot = (
            neptune_restore_source_pitr_options_.NeptuneRestoreSourcePitrOptions.from_dictionary(
                val
            )
        )

        # Return an object of this model
        return cls(
            val_backup,
            val_snapshot,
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
