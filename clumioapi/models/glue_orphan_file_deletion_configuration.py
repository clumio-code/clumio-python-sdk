#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='GlueOrphanFileDeletionConfiguration')


@dataclasses.dataclass
class GlueOrphanFileDeletionConfiguration:
    """Implementation of the 'GlueOrphanFileDeletionConfiguration' model.

    Attributes:
        Location

        OrphanFileRetentionPeriodInDays

        RunRateInHours

        Status:
            Whether orphan file deletion is enabled. possible values include "enabled" and
            "disabled".

    """

    Location: str | None = None
    OrphanFileRetentionPeriodInDays: int | None = None
    RunRateInHours: int | None = None
    Status: str | None = None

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
        val = dictionary.get('location', None)
        val_location = val

        val = dictionary.get('orphan_file_retention_period_in_days', None)
        val_orphan_file_retention_period_in_days = val

        val = dictionary.get('run_rate_in_hours', None)
        val_run_rate_in_hours = val

        val = dictionary.get('status', None)
        val_status = val

        # Return an object of this model
        return cls(
            val_location,
            val_orphan_file_retention_period_in_days,
            val_run_rate_in_hours,
            val_status,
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
