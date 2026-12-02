#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, Dict, Mapping, Optional, overload, Sequence, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='CreateBackupDeletionItemsV1Request')


@dataclasses.dataclass
class CreateBackupDeletionItemsV1Request:
    """Implementation of the 'CreateBackupDeletionItemsV1Request' model.

    Attributes:
        Items:
            Narrows down the results to only the items that satisfy the filter criteria. the
            following table lists
            the supported filter fields for this resource and the filter conditions that can
            be applied on those fields:

            +---------------------+------------------+-------------------------------------+
            |        field        | filter condition |             description             |
            +=====================+==================+=====================================+
            | from_date           | $gte             | filter backups whose start          |
            |                     |                  | timestamp is "greater than or equal |
            |                     |                  | to"                                 |
            |                     |                  | a given timestamp.                  |
            +---------------------+------------------+-------------------------------------+
            | to_date             | $lte             | filter backups whose start          |
            |                     |                  | timestamp is "less than or equal    |
            |                     |                  | to"                                 |
            |                     |                  | a given timestamp.                  |
            +---------------------+------------------+-------------------------------------+
            | older_than_in_days  | $eq              | filter backups whose start          |
            |                     |                  | timestamp is on or before           |
            |                     |                  | the given number of days.           |
            +---------------------+------------------+-------------------------------------+
            | datasource_type     | $eq              | filter backups whose data source    |
            |                     |                  | type is equal to the specified      |
            |                     |                  | string.                             |
            |                     |                  | the only supported value is `aws`.  |
            +---------------------+------------------+-------------------------------------+
            | entity_types        | $in              | filter backups with entity types.   |
            |                     |                  | possible values include             |
            |                     |                  | `ec2`, `ebs`, `rds_instance`,       |
            |                     |                  | `rds_cluster`,                      |
            |                     |                  | `ec2_mssql_database`, `dynamodb`    |
            |                     |                  | and `local_protection_group`.       |
            +---------------------+------------------+-------------------------------------+
            | asset_ids           | $in              | filter backups with these clumio    |
            |                     |                  | asset ids. max 4000 allowed.        |
            +---------------------+------------------+-------------------------------------+
            | backup_type         | $eq              | filter backups with the given       |
            |                     |                  | backup type. possible values are    |
            |                     |                  | `aws_ebs_volume_clumio_backup`,     |
            |                     |                  | `aws_ebs_volume_aws_snapshot`,      |
            |                     |                  | `aws_ec2_instance_clumio_backup`,   |
            |                     |                  | `aws_ec2_instance_aws_snapshot`,    |
            |                     |                  | `aws_rds_resource_rolling_backup`,  |
            |                     |                  | `aws_rds_resource_granular_backup`, |
            |                     |                  | `aws_dynamodb_snapshot`,            |
            |                     |                  | `aws_dynamodb_backup`,              |
            |                     |                  | `protection_group_backup`,          |
            |                     |                  | `protection_group_s3_asset_backup`, |
            |                     |                  | `ec2_mssql_database_backup` and     |
            |                     |                  | `ec2_mssql_vss_snapshot`.           |
            +---------------------+------------------+-------------------------------------+
            | assets              | $in              | filter backups with these asset     |
            |                     |                  | uuids. every field shown below is   |
            |                     |                  | required, including the nested      |
            |                     |                  | parent_entity.                      |
            |                     |                  |                                     |
            |                     |                  | {"assets":{"$in":[{"id":"asset-     |
            |                     |                  | uuid", "name":"asset-name",         |
            |                     |                  | "native_id":"native-id", "parent_en |
            |                     |                  | tity":{"type":"aws_environment",    |
            |                     |                  | "value":"parent-display-value",     |
            |                     |                  | "id":"parent-native-id"}}]}}        |
            |                     |                  |                                     |
            +---------------------+------------------+-------------------------------------+
            | protection_status   | $eq              | filter backups whose protection     |
            |                     |                  | status is equal to the specified    |
            |                     |                  | string.                             |
            +---------------------+------------------+-------------------------------------+
            | asset_status        | $eq              | filter backups whose asset status   |
            |                     |                  | is equal to the specified string.   |
            |                     |                  | possible                            |
            |                     |                  | values are `active` and `inactive`. |
            +---------------------+------------------+-------------------------------------+
            | aws_account_id      | $eq              | filter backups whose aws account id |
            |                     |                  | is equal to the specified string.   |
            +---------------------+------------------+-------------------------------------+
            | aws_region          | $eq              | filter backups whose aws region is  |
            |                     |                  | equal to the specified string.      |
            +---------------------+------------------+-------------------------------------+
            | mssql_host_id       | $eq              | filter backups whose mssql host id  |
            |                     |                  | is equal to the specified string.   |
            |                     |                  | applies                             |
            |                     |                  | to the `ec2_mssql_database` entity  |
            |                     |                  | type.                               |
            +---------------------+------------------+-------------------------------------+
            | protection_group_id | $eq              | filter s3 assets whose protection   |
            |                     |                  | group id is equal the specified     |
            |                     |                  | string.                             |
            +---------------------+------------------+-------------------------------------+

            for more information about filtering, refer to the filtering
            section of this guide.

    """

    Items: Sequence[object] | None = None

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
        val = dictionary.get('items', None)
        val_items = val

        # Return an object of this model
        return cls(
            val_items,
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
