#
# Copyright 2023. Clumio, A Commvault Company.
#

import re
from typing import Any, Iterator
import urllib.parse

from clumioapi import api_helper
from clumioapi import sdk_version
from clumioapi.controllers import base_controller
from clumioapi.controllers.types import aws_dynamodb_tables_types
from clumioapi.exceptions import clumio_exception
from clumioapi.models import list_dynamo_db_table_pitr_intervals_response
from clumioapi.models import list_dynamo_db_table_response
from clumioapi.models import read_dynamo_db_table_response
import requests
import retrying


class AwsDynamodbTablesV1Controller:
    """A Controller to access Endpoints for aws-dynamodb-tables resource."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller
        self.client = self.controller.client
        self.headers = {
            'accept': 'application/api.clumio.aws-dynamodb-tables=v1+json',
            'x-clumio-organizationalunit-context': self.controller.config.organizational_unit_context,
            'x-clumio-api-client': 'clumio-python-sdk',
            'x-clumio-sdk-version': f'clumio-python-sdk:{sdk_version}',
        }
        if self.controller.config.custom_headers != None:
            self.headers.update(self.controller.config.custom_headers)

    def list_aws_dynamodb_tables(
        self,
        limit: int | None = None,
        start: str | None = None,
        sort: str | None = None,
        filter: (
            aws_dynamodb_tables_types.ListAwsDynamodbTablesV1FilterT
            | aws_dynamodb_tables_types.ListAwsDynamodbTablesV1FilterTypeDef
            | None
        ) = None,
        embed: str | None = None,
        lookback_days: int | None = None,
        **kwargs,
    ) -> list_dynamo_db_table_response.ListDynamoDBTableResponse:
        """Retrieve a list of DynamoDB tables.

        Args:
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
            sort:
                Sets the sort order of the results. By default, results are sorted in ascending
                order by the specified field name. To sort in descending order, prefix the field
                name with a minus sign (`-`). Multiple fields may be provided as a comma-
                separated
                list, in which case sorting is performed in the order the fields are provided.

                The following table lists the supported sort fields for this resource:

                +--------------+---------------------------------------------------+
                |  Sort Field  |                    Description                    |
                +==============+===================================================+
                | name         | Sorts the results by table name.                  |
                +--------------+---------------------------------------------------+
                | aws_region   | Sorts the results by AWS region (e.g. us-east-1). |
                +--------------+---------------------------------------------------+
                | size         | Sorts the results by table size.                  |
                +--------------+---------------------------------------------------+
                | item_count   | Sorts the results by item count.                  |
                +--------------+---------------------------------------------------+
                | table_status | Sorts the results by table status.                |
                +--------------+---------------------------------------------------+
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following
                table lists the supported filter fields for this resource and the filter
                conditions that can
                be applied on those fields:

                +---------------------------+------------------+-------------------------------+
                |           Field           | Filter Condition |          Description          |
                +===========================+==================+===============================+
                | environment_id            | $eq              | The Clumio-assigned ID of the |
                |                           |                  | AWS environment.              |
                +---------------------------+------------------+-------------------------------+
                | name                      | $contains        | The AWS-assigned name of this |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"name":{"$contains":" |
                |                           |                  | dev"}} retrieves all DynamoDB |
                |                           |                  | tables with "dev" in          |
                |                           |                  | their name.                   |
                +---------------------------+------------------+-------------------------------+
                | table_native_id           | $eq              | The AWS-assigned ID of the    |
                |                           |                  | DynamoDB Table. For example,  |
                |                           |                  | filter={"table_native_id":{"$ |
                |                           |                  | eq":"07463bd7-7b66-4748-921c- |
                |                           |                  | 25c9a83c6c3c"}}               |
                +---------------------------+------------------+-------------------------------+
                | aws_region                | $eq              | The AWS region of a given     |
                |                           |                  | account to which this         |
                |                           |                  | resource belongs. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"account_native_id":{ |
                |                           |                  | "$eq":"789901323485"},        |
                |                           |                  | "aws_region":{"$eq":"us-      |
                |                           |                  | east-1"}} retrieves DynamoDB  |
                |                           |                  | tables in region us-east-1 in |
                |                           |                  | account 789901323485.         |
                +---------------------------+------------------+-------------------------------+
                | account_native_id         | $eq              | The AWS-assigned ID of the    |
                |                           |                  | account to which this         |
                |                           |                  | resource belongs. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"account_native_id":{ |
                |                           |                  | "$eq":"789901323485"}}        |
                |                           |                  | retrieves DynamoDB tables     |
                |                           |                  | across all regions in account |
                |                           |                  | 789901323485.                 |
                +---------------------------+------------------+-------------------------------+
                | tags.id                   | $all             | The Clumio-assigned ID(s) of  |
                |                           |                  | AWS tag(s) applied to this    |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"tags.id":{"$all":["c |
                |                           |                  | 764b152-5819-11ea-bb9f-       |
                |                           |                  | b2e1c9a040ad","c764abb6-5819- |
                |                           |                  | 11ea-bb9f-b2e1c9a040ad"]}}    |
                |                           |                  | retrieves all DynamoDB tables |
                |                           |                  | that are associated with the  |
                |                           |                  | 2 AWS tags identified by      |
                |                           |                  | these                         |
                |                           |                  | IDs. If multiple tags are     |
                |                           |                  | specified, all of them must   |
                |                           |                  | be applied to the same        |
                |                           |                  | DynamoDB                      |
                |                           |                  | table.                        |
                +---------------------------+------------------+-------------------------------+
                | protection_info.policy_id | $eq              | The Clumio-assigned ID of the |
                |                           |                  | policy protecting this        |
                |                           |                  | resource.                     |
                +---------------------------+------------------+-------------------------------+
                | protection_status         | $in              | The protection status of this |
                |                           |                  | resource. Possible values     |
                |                           |                  | include protected,            |
                |                           |                  | unprotected, and unsupported. |
                +---------------------------+------------------+-------------------------------+
                | deactivated               | $eq              | Filter assets protected by a  |
                |                           |                  | deactivated policy.           |
                +---------------------------+------------------+-------------------------------+
                | backup_status             | $in              | The backup status of this     |
                |                           |                  | resource. Possible values     |
                |                           |                  | include success,              |
                |                           |                  | partial_success, failure and  |
                |                           |                  | no_backup.                    |
                +---------------------------+------------------+-------------------------------+
                | is_deleted                | $eq,$in          | The deletion status of this   |
                |                           |                  | resource. If not specified,   |
                |                           |                  | retrieves only active         |
                |                           |                  | DynamoDB                      |
                |                           |                  | tables. filter={"is_deleted": |
                |                           |                  | {"$in":["true","false"]}}     |
                +---------------------------+------------------+-------------------------------+

                For more information about filtering, refer to the Filtering section
                of this guide.
            embed:
                Embeds the details of each associated resource. Set the parameter to one of the
                following
                embeddable links to include additional details associated with the resource.

                +------------------------+-----------------------------------------------------+
                |    Embeddable Link     |                     Description                     |
                +========================+=====================================================+
                | read-policy-definition | Embeds the definition of the policy associated with |
                |                        | this resource. Unprotected resources                |
                |                        | will not have an associated policy. For example,    |
                |                        | embed=read-policy-definition                        |
                +------------------------+-----------------------------------------------------+

                For more information about embedded links, refer to the Embedding
                Referenced Resources section of this guide.
            lookback_days:
                Calculate backup status for the last `lookback_days` days.
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_dynamo_db_table_response.ListDynamoDBTableResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/datasources/aws/dynamodb-tables'

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'start': start,
            'sort': sort,
            'filter': api_helper.to_filter_query_str(
                filter, aws_dynamodb_tables_types.ListAwsDynamodbTablesV1FilterT
            ),
            'embed': embed,
            'lookback_days': lookback_days,
        }

        resp_instance: list_dynamo_db_table_response.ListDynamoDBTableResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'list_aws_dynamodb_tables for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def read_aws_dynamodb_table(
        self,
        table_id: str | None = None,
        lookback_days: int | None = None,
        embed: str | None = None,
        **kwargs,
    ) -> read_dynamo_db_table_response.ReadDynamoDBTableResponse:
        """Returns a representation of specified DynamoDB table.

        Args:
            table_id:
                Performs the operation on the DynamoDB table with the specified ID.
            lookback_days:
                Calculate backup status for the last `lookback_days` days.
            embed:
                Embeds the details of an associated resource. Set the parameter to one of the
                following embeddable links to include additional details associated with the
                resource.

                +------------------------+-----------------------------------------------------+
                |    Embeddable Link     |                     Description                     |
                +========================+=====================================================+
                | read-policy-definition | Embeds the associated policy of a protected         |
                |                        | DynamoDB table into the response. For example,      |
                |                        | embed=read-policy-definition                        |
                +------------------------+-----------------------------------------------------+

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return read_dynamo_db_table_response.ReadDynamoDBTableResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/datasources/aws/dynamodb-tables/{table_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'table_id': table_id}
        )

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'lookback_days': lookback_days,
            'embed': embed,
        }

        resp_instance: read_dynamo_db_table_response.ReadDynamoDBTableResponse
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'read_aws_dynamodb_table for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def list_aws_dynamodb_table_pitr_intervals(
        self,
        table_id: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        filter: (
            aws_dynamodb_tables_types.ListAwsDynamodbTablePitrIntervalsV1FilterT
            | aws_dynamodb_tables_types.ListAwsDynamodbTablePitrIntervalsV1FilterTypeDef
            | None
        ) = None,
        **kwargs,
    ) -> list_dynamo_db_table_pitr_intervals_response.ListDynamoDBTablePitrIntervalsResponse:
        """Returns a list of time intervals (start timestamp and end timestamp) in which
        the DynamoDB table
        can be restored to a point in time from its SecureVault backups. Use these
        intervals to choose
        a valid `timestamp` for the
        [POST /restores/aws/dynamodb-tables](#operation/restore-aws-dynamodb-table)
        endpoint,
        and set `continuous_backup.type` to `clumio_pitr` in that request.

        Args:
            table_id:
                Performs the operation on the DynamoDB table with the specified ID.
                Use the [GET /datasources/aws/dynamodb-tables](#operation/list-aws-dynamodb-
                tables)
                endpoint to fetch valid values.
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page token used to browse the collection. Leave this parameter empty to
                get the first page.
                The response carries the token for the next page in its `_links._next.href`
                link; when that link
                is absent, there are no more pages.
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following table lists
                the supported filter fields for this resource and the filter conditions that can
                be applied on those fields:

                +-----------+------------------+-----------------------------------------------+
                |   Field   | Filter Condition |                  Description                  |
                +===========+==================+===============================================+
                | timestamp | $lte, $gt        | Filter PITR intervals whose range is "less    |
                |           |                  | than or equal to" or                          |
                |           |                  | "greater than" a given timestamp, in RFC-3339 |
                |           |                  | format. The $gt                               |
                |           |                  | condition is required. The window from $gt to |
                |           |                  | $lte                                          |
                |           |                  | (or to now, if $lte is not set) can be at     |
                |           |                  | most 99 days.                                 |
                |           |                  | For example, {"timestamp":{"$gt":"2024-01-    |
                |           |                  | 01T00:00:00Z","$lte":"2024-01-02T00:00:00Z"}} |
                +-----------+------------------+-----------------------------------------------+

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_dynamo_db_table_pitr_intervals_response.ListDynamoDBTablePitrIntervalsResponse.from_response(
                resp
            )

        # Prepare query URL
        _url_path = '/datasources/aws/dynamodb-tables/{table_id}/pitr-intervals'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'table_id': table_id}
        )

        if start:
            _url_path = f'{_url_path}?start={start}'

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'filter': api_helper.to_filter_query_str(
                filter, aws_dynamodb_tables_types.ListAwsDynamodbTablePitrIntervalsV1FilterT
            ),
        }

        resp_instance: (
            list_dynamo_db_table_pitr_intervals_response.ListDynamoDBTablePitrIntervalsResponse
        )
        # Execute request
        resp: requests.Response
        try:
            resp = self.client.get(
                _url_path,
                headers=self.headers,
                params=_query_parameters,
                raw_response=True,
                **kwargs,
            )
        except requests.exceptions.HTTPError as e:
            resp = e.response

        if not resp.ok:
            error_str = f'list_aws_dynamodb_table_pitr_intervals for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance


class AwsDynamodbTablesV1ControllerPaginator:
    """A Controller to access Endpoints for aws-dynamodb-tables resource with pagination."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_aws_dynamodb_tables(
        self,
        limit: int | None = None,
        start: str | None = None,
        sort: str | None = None,
        filter: (
            aws_dynamodb_tables_types.ListAwsDynamodbTablesV1FilterT
            | aws_dynamodb_tables_types.ListAwsDynamodbTablesV1FilterTypeDef
            | None
        ) = None,
        embed: str | None = None,
        lookback_days: int | None = None,
        **kwargs,
    ) -> Iterator[list_dynamo_db_table_response.ListDynamoDBTableResponse]:
        """Retrieve a list of DynamoDB tables.

        Args:
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page number used to browse the collection.
                Pages are indexed starting from 1 (i.e., `start=1`).
            sort:
                Sets the sort order of the results. By default, results are sorted in ascending
                order by the specified field name. To sort in descending order, prefix the field
                name with a minus sign (`-`). Multiple fields may be provided as a comma-
                separated
                list, in which case sorting is performed in the order the fields are provided.

                The following table lists the supported sort fields for this resource:

                +--------------+---------------------------------------------------+
                |  Sort Field  |                    Description                    |
                +==============+===================================================+
                | name         | Sorts the results by table name.                  |
                +--------------+---------------------------------------------------+
                | aws_region   | Sorts the results by AWS region (e.g. us-east-1). |
                +--------------+---------------------------------------------------+
                | size         | Sorts the results by table size.                  |
                +--------------+---------------------------------------------------+
                | item_count   | Sorts the results by item count.                  |
                +--------------+---------------------------------------------------+
                | table_status | Sorts the results by table status.                |
                +--------------+---------------------------------------------------+
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following
                table lists the supported filter fields for this resource and the filter
                conditions that can
                be applied on those fields:

                +---------------------------+------------------+-------------------------------+
                |           Field           | Filter Condition |          Description          |
                +===========================+==================+===============================+
                | environment_id            | $eq              | The Clumio-assigned ID of the |
                |                           |                  | AWS environment.              |
                +---------------------------+------------------+-------------------------------+
                | name                      | $contains        | The AWS-assigned name of this |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"name":{"$contains":" |
                |                           |                  | dev"}} retrieves all DynamoDB |
                |                           |                  | tables with "dev" in          |
                |                           |                  | their name.                   |
                +---------------------------+------------------+-------------------------------+
                | table_native_id           | $eq              | The AWS-assigned ID of the    |
                |                           |                  | DynamoDB Table. For example,  |
                |                           |                  | filter={"table_native_id":{"$ |
                |                           |                  | eq":"07463bd7-7b66-4748-921c- |
                |                           |                  | 25c9a83c6c3c"}}               |
                +---------------------------+------------------+-------------------------------+
                | aws_region                | $eq              | The AWS region of a given     |
                |                           |                  | account to which this         |
                |                           |                  | resource belongs. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"account_native_id":{ |
                |                           |                  | "$eq":"789901323485"},        |
                |                           |                  | "aws_region":{"$eq":"us-      |
                |                           |                  | east-1"}} retrieves DynamoDB  |
                |                           |                  | tables in region us-east-1 in |
                |                           |                  | account 789901323485.         |
                +---------------------------+------------------+-------------------------------+
                | account_native_id         | $eq              | The AWS-assigned ID of the    |
                |                           |                  | account to which this         |
                |                           |                  | resource belongs. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"account_native_id":{ |
                |                           |                  | "$eq":"789901323485"}}        |
                |                           |                  | retrieves DynamoDB tables     |
                |                           |                  | across all regions in account |
                |                           |                  | 789901323485.                 |
                +---------------------------+------------------+-------------------------------+
                | tags.id                   | $all             | The Clumio-assigned ID(s) of  |
                |                           |                  | AWS tag(s) applied to this    |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"tags.id":{"$all":["c |
                |                           |                  | 764b152-5819-11ea-bb9f-       |
                |                           |                  | b2e1c9a040ad","c764abb6-5819- |
                |                           |                  | 11ea-bb9f-b2e1c9a040ad"]}}    |
                |                           |                  | retrieves all DynamoDB tables |
                |                           |                  | that are associated with the  |
                |                           |                  | 2 AWS tags identified by      |
                |                           |                  | these                         |
                |                           |                  | IDs. If multiple tags are     |
                |                           |                  | specified, all of them must   |
                |                           |                  | be applied to the same        |
                |                           |                  | DynamoDB                      |
                |                           |                  | table.                        |
                +---------------------------+------------------+-------------------------------+
                | protection_info.policy_id | $eq              | The Clumio-assigned ID of the |
                |                           |                  | policy protecting this        |
                |                           |                  | resource.                     |
                +---------------------------+------------------+-------------------------------+
                | protection_status         | $in              | The protection status of this |
                |                           |                  | resource. Possible values     |
                |                           |                  | include protected,            |
                |                           |                  | unprotected, and unsupported. |
                +---------------------------+------------------+-------------------------------+
                | deactivated               | $eq              | Filter assets protected by a  |
                |                           |                  | deactivated policy.           |
                +---------------------------+------------------+-------------------------------+
                | backup_status             | $in              | The backup status of this     |
                |                           |                  | resource. Possible values     |
                |                           |                  | include success,              |
                |                           |                  | partial_success, failure and  |
                |                           |                  | no_backup.                    |
                +---------------------------+------------------+-------------------------------+
                | is_deleted                | $eq,$in          | The deletion status of this   |
                |                           |                  | resource. If not specified,   |
                |                           |                  | retrieves only active         |
                |                           |                  | DynamoDB                      |
                |                           |                  | tables. filter={"is_deleted": |
                |                           |                  | {"$in":["true","false"]}}     |
                +---------------------------+------------------+-------------------------------+

                For more information about filtering, refer to the Filtering section
                of this guide.
            embed:
                Embeds the details of each associated resource. Set the parameter to one of the
                following
                embeddable links to include additional details associated with the resource.

                +------------------------+-----------------------------------------------------+
                |    Embeddable Link     |                     Description                     |
                +========================+=====================================================+
                | read-policy-definition | Embeds the definition of the policy associated with |
                |                        | this resource. Unprotected resources                |
                |                        | will not have an associated policy. For example,    |
                |                        | embed=read-policy-definition                        |
                +------------------------+-----------------------------------------------------+

                For more information about embedded links, refer to the Embedding
                Referenced Resources section of this guide.
            lookback_days:
                Calculate backup status for the last `lookback_days` days.
        """
        controller = AwsDynamodbTablesV1Controller(self.controller)
        while True:
            response = controller.list_aws_dynamodb_tables(
                limit=limit,
                start=start,
                sort=sort,
                filter=filter,
                embed=embed,
                lookback_days=lookback_days,
                **kwargs,
            )
            yield response
            next_link = response.Links.Next  # type: ignore
            if not next_link:
                break
            next_link = next_link.Href
            if match := re.search(r'start=([^&]+)', next_link):  # type: ignore
                start = match.group(1)
            else:
                raise clumio_exception.ClumioException(
                    'Next link is malformed. Please contact clumio support.'
                )

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_aws_dynamodb_table_pitr_intervals(
        self,
        table_id: str | None = None,
        limit: int | None = None,
        start: str | None = None,
        filter: (
            aws_dynamodb_tables_types.ListAwsDynamodbTablePitrIntervalsV1FilterT
            | aws_dynamodb_tables_types.ListAwsDynamodbTablePitrIntervalsV1FilterTypeDef
            | None
        ) = None,
        **kwargs,
    ) -> Iterator[
        list_dynamo_db_table_pitr_intervals_response.ListDynamoDBTablePitrIntervalsResponse
    ]:
        """Returns a list of time intervals (start timestamp and end timestamp) in which
        the DynamoDB table
        can be restored to a point in time from its SecureVault backups. Use these
        intervals to choose
        a valid `timestamp` for the
        [POST /restores/aws/dynamodb-tables](#operation/restore-aws-dynamodb-table)
        endpoint,
        and set `continuous_backup.type` to `clumio_pitr` in that request.

        Args:
            table_id:
                Performs the operation on the DynamoDB table with the specified ID.
                Use the [GET /datasources/aws/dynamodb-tables](#operation/list-aws-dynamodb-
                tables)
                endpoint to fetch valid values.
            limit:
                Limits the size of the items returned in the response.
            start:
                Sets the page token used to browse the collection. Leave this parameter empty to
                get the first page.
                The response carries the token for the next page in its `_links._next.href`
                link; when that link
                is absent, there are no more pages.
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following table lists
                the supported filter fields for this resource and the filter conditions that can
                be applied on those fields:

                +-----------+------------------+-----------------------------------------------+
                |   Field   | Filter Condition |                  Description                  |
                +===========+==================+===============================================+
                | timestamp | $lte, $gt        | Filter PITR intervals whose range is "less    |
                |           |                  | than or equal to" or                          |
                |           |                  | "greater than" a given timestamp, in RFC-3339 |
                |           |                  | format. The $gt                               |
                |           |                  | condition is required. The window from $gt to |
                |           |                  | $lte                                          |
                |           |                  | (or to now, if $lte is not set) can be at     |
                |           |                  | most 99 days.                                 |
                |           |                  | For example, {"timestamp":{"$gt":"2024-01-    |
                |           |                  | 01T00:00:00Z","$lte":"2024-01-02T00:00:00Z"}} |
                +-----------+------------------+-----------------------------------------------+

        """
        controller = AwsDynamodbTablesV1Controller(self.controller)
        while True:
            response = controller.list_aws_dynamodb_table_pitr_intervals(
                table_id=table_id, limit=limit, start=start, filter=filter, **kwargs
            )
            yield response
            next_link = response.Links.Next  # type: ignore
            if not next_link:
                break
            next_link = next_link.Href
            if match := re.search(r'start=([^&]+)', next_link):  # type: ignore
                start = match.group(1)
            else:
                raise clumio_exception.ClumioException(
                    'Next link is malformed. Please contact clumio support.'
                )
