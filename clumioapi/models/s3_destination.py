#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
from clumioapi.models import s3_replication_time as s3_replication_time_
import requests

T = TypeVar('T', bound='S3Destination')


@dataclasses.dataclass
class S3Destination:
    """Implementation of the 'S3Destination' model.

    Specifies information about where to publish analysis or configuration results.

    Attributes:
        Account:
            Destination bucket owner account id.

        Bucket:
            The amazon resource name (arn) of the bucket where
            you want amazon s3 to store the results.

        ReplicationTime:
            A container specifying s3 replication time control (s3 rtc)
            related information.

    """

    Account: str | None = None
    Bucket: str | None = None
    ReplicationTime: s3_replication_time_.S3ReplicationTime | None = None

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
        val = dictionary.get('account', None)
        val_account = val

        val = dictionary.get('bucket', None)
        val_bucket = val

        val = dictionary.get('replication_time', None)
        val_replication_time = s3_replication_time_.S3ReplicationTime.from_dictionary(val)

        # Return an object of this model
        return cls(
            val_account,
            val_bucket,
            val_replication_time,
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
