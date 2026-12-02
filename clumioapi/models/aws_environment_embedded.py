#
# Copyright 2023. Clumio, A Commvault Company.
#
import dataclasses
from typing import Any, ClassVar, Dict, Mapping, Optional, overload, TypeVar

from clumioapi import api_helper
import requests

T = TypeVar('T', bound='AWSEnvironmentEmbedded')


@dataclasses.dataclass
class AWSEnvironmentEmbedded:
    """Implementation of the 'AWSEnvironmentEmbedded' model.

    Embedded responses related to the resource.

    Attributes:
        ReadAwsEnvironmentDocumentdbProtectionStats:
            Embedded aws documentdb statistics for each aws environment.

        ReadAwsEnvironmentDynamodbTablesProtectionStats:
            Embedded aws dynamodb statistics for each aws environment.

        ReadAwsEnvironmentEbsVolumesProtectionStats:
            Embedded aws ebs statistics for each aws environment.

        ReadAwsEnvironmentEc2InstancesProtectionStats:
            Embedded aws ec2 statistics for each aws environment.

        ReadAwsEnvironmentEc2MssqlProtectionStats:
            Embedded microsoft sql server on ec2 statistics for each aws environment.

        ReadAwsEnvironmentIcebergTablesProtectionStats:
            Embedded aws iceberg statistics for each aws environment.

        ReadAwsEnvironmentNeptuneProtectionStats:
            Embedded aws neptune statistics for each aws environment.

        ReadAwsEnvironmentProtectionGroupsProtectionStats:
            Embedded protection group statistics for each aws environment.

        ReadAwsEnvironmentRdsResourcesProtectionStats:
            Embedded aws rds statistics for each aws environment.

        ReadAwsEnvironmentsBackupStatusStats:
            Backup statistics for each aws environment.

    """

    # Maps Python attribute names to API keys that cannot be recovered from the
    # attribute name, so serialization round-trips correctly. E.g. attribute
    # ``Eq`` <-> key ``$eq``, ``Links`` <-> ``_links``, ``Type`` <-> ``@type``.
    _names: ClassVar[Dict[str, str]] = {
        'ReadAwsEnvironmentDocumentdbProtectionStats': 'read-aws-environment-documentdb-protection-stats',
        'ReadAwsEnvironmentDynamodbTablesProtectionStats': 'read-aws-environment-dynamodb-tables-protection-stats',
        'ReadAwsEnvironmentEbsVolumesProtectionStats': 'read-aws-environment-ebs-volumes-protection-stats',
        'ReadAwsEnvironmentEc2InstancesProtectionStats': 'read-aws-environment-ec2-instances-protection-stats',
        'ReadAwsEnvironmentEc2MssqlProtectionStats': 'read-aws-environment-ec2-mssql-protection-stats',
        'ReadAwsEnvironmentIcebergTablesProtectionStats': 'read-aws-environment-iceberg-tables-protection-stats',
        'ReadAwsEnvironmentNeptuneProtectionStats': 'read-aws-environment-neptune-protection-stats',
        'ReadAwsEnvironmentProtectionGroupsProtectionStats': 'read-aws-environment-protection-groups-protection-stats',
        'ReadAwsEnvironmentRdsResourcesProtectionStats': 'read-aws-environment-rds-resources-protection-stats',
        'ReadAwsEnvironmentsBackupStatusStats': 'read-aws-environments-backup-status-stats',
    }

    ReadAwsEnvironmentDocumentdbProtectionStats: object | None = None
    ReadAwsEnvironmentDynamodbTablesProtectionStats: object | None = None
    ReadAwsEnvironmentEbsVolumesProtectionStats: object | None = None
    ReadAwsEnvironmentEc2InstancesProtectionStats: object | None = None
    ReadAwsEnvironmentEc2MssqlProtectionStats: object | None = None
    ReadAwsEnvironmentIcebergTablesProtectionStats: object | None = None
    ReadAwsEnvironmentNeptuneProtectionStats: object | None = None
    ReadAwsEnvironmentProtectionGroupsProtectionStats: object | None = None
    ReadAwsEnvironmentRdsResourcesProtectionStats: object | None = None
    ReadAwsEnvironmentsBackupStatusStats: object | None = None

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
        val = dictionary.get('read-aws-environment-documentdb-protection-stats', None)
        val_read_aws_environment_documentdb_protection_stats = val

        val = dictionary.get('read-aws-environment-dynamodb-tables-protection-stats', None)
        val_read_aws_environment_dynamodb_tables_protection_stats = val

        val = dictionary.get('read-aws-environment-ebs-volumes-protection-stats', None)
        val_read_aws_environment_ebs_volumes_protection_stats = val

        val = dictionary.get('read-aws-environment-ec2-instances-protection-stats', None)
        val_read_aws_environment_ec2_instances_protection_stats = val

        val = dictionary.get('read-aws-environment-ec2-mssql-protection-stats', None)
        val_read_aws_environment_ec2_mssql_protection_stats = val

        val = dictionary.get('read-aws-environment-iceberg-tables-protection-stats', None)
        val_read_aws_environment_iceberg_tables_protection_stats = val

        val = dictionary.get('read-aws-environment-neptune-protection-stats', None)
        val_read_aws_environment_neptune_protection_stats = val

        val = dictionary.get('read-aws-environment-protection-groups-protection-stats', None)
        val_read_aws_environment_protection_groups_protection_stats = val

        val = dictionary.get('read-aws-environment-rds-resources-protection-stats', None)
        val_read_aws_environment_rds_resources_protection_stats = val

        val = dictionary.get('read-aws-environments-backup-status-stats', None)
        val_read_aws_environments_backup_status_stats = val

        # Return an object of this model
        return cls(
            val_read_aws_environment_documentdb_protection_stats,
            val_read_aws_environment_dynamodb_tables_protection_stats,
            val_read_aws_environment_ebs_volumes_protection_stats,
            val_read_aws_environment_ec2_instances_protection_stats,
            val_read_aws_environment_ec2_mssql_protection_stats,
            val_read_aws_environment_iceberg_tables_protection_stats,
            val_read_aws_environment_neptune_protection_stats,
            val_read_aws_environment_protection_groups_protection_stats,
            val_read_aws_environment_rds_resources_protection_stats,
            val_read_aws_environments_backup_status_stats,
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
