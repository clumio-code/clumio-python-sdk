#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='RegionConfigurationModel')


@dataclasses.dataclass
class RegionConfigurationModel:
    """Implementation of the 'RegionConfigurationModel' model.

    RegionConfigurationModel contains the configuration of a single GCP regionof the
    connection.

    Attributes:
        InventoryBridgeBucketName:
            The inventory bridge bucket for the region.

        Region:
            The gcp region the configuration applies to.

    """

    InventoryBridgeBucketName: str | None = None
    Region: str | None = None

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
        val = dictionary.get('inventory_bridge_bucket_name', None)
        val_inventory_bridge_bucket_name = val

        val = dictionary.get('region', None)
        val_region = val

        # Return an object of this model
        return cls(
            val_inventory_bridge_bucket_name,
            val_region,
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
