#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import s3_destination as s3_destination_
from clumioapi.models import s3_replication_rule_filter as s3_replication_rule_filter_
import requests

T = TypeVar('T', bound='S3ReplicationRule')


@dataclasses.dataclass
class S3ReplicationRule:
    """Implementation of the 'S3ReplicationRule' model.

    Specifies which Amazon S3 objects to replicate and where to store the replicas.

    Attributes:
        Destination:
            Specifies information about where to publish analysis or configuration results.

        Filter:
            A filter that identifies the subset of objects
            to which the replication rule applies.

        Id:
            A unique identifier for the rule (max 255 characters).

        Status:
            Specifies whether the rule is enabled.

    """

    Destination: s3_destination_.S3Destination | None = None
    Filter: s3_replication_rule_filter_.S3ReplicationRuleFilter | None = None
    Id: str | None = None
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
        val = dictionary.get('destination', None)
        val_destination = s3_destination_.S3Destination.from_dictionary(val)

        val = dictionary.get('filter', None)
        val_filter = s3_replication_rule_filter_.S3ReplicationRuleFilter.from_dictionary(val)

        val = dictionary.get('id', None)
        val_id = val

        val = dictionary.get('status', None)
        val_status = val

        # Return an object of this model
        return cls(
            val_destination,
            val_filter,
            val_id,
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
