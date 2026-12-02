#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='GrrSource')


@dataclasses.dataclass
class GrrSource:
    """Implementation of the 'GrrSource' model.

    The RDS database backup to be queried.

    Attributes:
        BackupId:
            Performs the operation on a database within the specified backup.
            use the [get /backups/aws/rds-resources](#operation/list-backup-aws-rds-
            resources)
            endpoint to fetch valid values.

        DatabaseName:
            Performs the operation on the database with the specified name.
            use the [get /backups/aws/rds-resources/{backup_id}/databases](#operation/list-
            backup-aws-rds-resource-databases)
            endpoint to fetch valid values.

    """

    BackupId: str | None = None
    DatabaseName: str | None = None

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
        val = dictionary.get('backup_id', None)
        val_backup_id = val

        val = dictionary.get('database_name', None)
        val_database_name = val

        # Return an object of this model
        return cls(
            val_backup_id,
            val_database_name,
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
