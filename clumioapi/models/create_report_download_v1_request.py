#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='CreateReportDownloadV1Request')

SpecVersionValues = [
    '1.2',
]
TypeValues = [
    'activity',
    'audit',
    'consumption',
]


@dataclasses.dataclass
class CreateReportDownloadV1Request:
    """Implementation of the 'CreateReportDownloadV1Request' model.

    Attributes:
        FileName:
            The name of the report. field cannot be empty.

        Filter:
            |
            |                   |                  |                   | ["9c2934fc-ff4d-  |
            |                   |                  |                   | 11e9-8e11-        |
            |                   |                  |                   | 76706df7fe01"]}}  |
            |                   |                  |                   |                   |
            |                   |                  |                   |                   |
            +-------------------+------------------+-------------------+-------------------+

            for more information about filtering, refer to the
            filtering section of this guide.

        SpecVersion:
            The focus spec version of the report.
            only the `focus` type takes it, and it defaults to 1.2.

        Type:
            The report type. examples of report types include, "activity", "audit", and
            "consumption".

    """

    FileName: str | None = None
    Filter: str | None = None

    SpecVersion: str | None = None

    Type: str | None = None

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
        val = dictionary.get('file_name', None)
        val_file_name = val

        val = dictionary.get('filter', None)
        val_filter = val

        val = dictionary.get('spec_version', None)
        val_spec_version = val

        val = dictionary.get('type', None)
        val_type = val

        # Return an object of this model
        return cls(
            val_file_name,
            val_filter,
            val_spec_version,
            val_type,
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
