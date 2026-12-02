#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='IcebergOnS3TablesTemplateInfo')


@dataclasses.dataclass
class IcebergOnS3TablesTemplateInfo:
    """Implementation of the 'IcebergOnS3TablesTemplateInfo' model.

    IcebergOnS3TablesTemplateInfo is the latest available information for the
    IcebergOnS3Tables feature.

    Attributes:
        AvailableTemplateMinorVersion:
            The latest available feature minor version for the asset.

        AvailableTemplateVersion:
            The latest available feature version for the asset.

    """

    AvailableTemplateMinorVersion: str | None = None
    AvailableTemplateVersion: str | None = None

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
        val = dictionary.get('available_template_minor_version', None)
        val_available_template_minor_version = val

        val = dictionary.get('available_template_version', None)
        val_available_template_version = val

        # Return an object of this model
        return cls(
            val_available_template_minor_version,
            val_available_template_version,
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
