#
# Copyright 2023. Clumio, A Commvault Company.
#

import re
from typing import Any, Iterator
import urllib.parse

from clumioapi import api_helper
from clumioapi import sdk_version
from clumioapi.controllers import base_controller
from clumioapi.controllers.types import aws_rds_resources_types
from clumioapi.exceptions import clumio_exception
from clumioapi.models import list_rds_resources_response
from clumioapi.models import read_rds_resource_response
import requests
import retrying


class AwsRdsResourcesV1Controller:
    """A Controller to access Endpoints for aws-rds-resources resource."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller
        self.client = self.controller.client
        self.headers = {
            'accept': 'application/api.clumio.aws-rds-resources=v1+json',
            'x-clumio-organizationalunit-context': self.controller.config.organizational_unit_context,
            'x-clumio-api-client': 'clumio-python-sdk',
            'x-clumio-sdk-version': f'clumio-python-sdk:{sdk_version}',
        }
        if self.controller.config.custom_headers != None:
            self.headers.update(self.controller.config.custom_headers)

    def list_aws_rds_resources(
        self,
        limit: int | None = None,
        start: str | None = None,
        sort: str | None = None,
        filter: (
            aws_rds_resources_types.ListAwsRdsResourcesV1FilterT
            | aws_rds_resources_types.ListAwsRdsResourcesV1FilterTypeDef
            | None
        ) = None,
        embed: str | None = None,
        lookback_days: int | None = None,
        **kwargs,
    ) -> list_rds_resources_response.ListRdsResourcesResponse:
        """Retrieve a list of RDS resources.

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

                +------------+---------------------------------------------------+
                | Sort Field |                    Description                    |
                +============+===================================================+
                | name       | Sorts the results by database name.               |
                +------------+---------------------------------------------------+
                | aws_region | Sorts the results by AWS region (e.g. us-east-1). |
                +------------+---------------------------------------------------+
                | size       | Sorts the results by size.                        |
                +------------+---------------------------------------------------+
                | engine     | Sorts the results by database engine.             |
                +------------+---------------------------------------------------+
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following
                table lists the supported filter fields for this resource and the filter
                conditions that can
                be applied on those fields:

                +---------------------------+------------------+-------------------------------+
                |           Field           | Filter Condition |          Description          |
                +===========================+==================+===============================+
                | asset_id                  | $in              | The Clumio-assigned IDs of    |
                |                           |                  | the RDS resources to return,  |
                |                           |                  | with other filters still      |
                |                           |                  | applied.                      |
                |                           |                  | For example,                  |
                |                           |                  | filter={"asset_id":{"$in":["c |
                |                           |                  | 764b152-5819-11ea-            |
                |                           |                  | bb9f-b2e1c9a040ad"]}}         |
                +---------------------------+------------------+-------------------------------+
                | resource_native_id        | $eq              | The AWS-assigned ID of this   |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"resource_native_id": |
                |                           |                  | {"$eq":"db-                   |
                |                           |                  | CRYU5ABKC4Y2IO3NZISYPIZNBA"}} |
                +---------------------------+------------------+-------------------------------+
                | name                      | $contains        | The AWS-assigned name of this |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"name":{"$contains":" |
                |                           |                  | dev"}} retrieves all RDS      |
                |                           |                  | resources with "dev" in       |
                |                           |                  | their name.                   |
                +---------------------------+------------------+-------------------------------+
                | account_native_id         | $eq              | The AWS-assigned ID of the    |
                |                           |                  | account to which this         |
                |                           |                  | resource belongs. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"account_native_id":{ |
                |                           |                  | "$eq":"789901323485"}}        |
                |                           |                  | retrieves RDS resources       |
                |                           |                  | across all regions in account |
                |                           |                  | 789901323485.                 |
                +---------------------------+------------------+-------------------------------+
                | environment_id            | $eq              | The Clumio-assigned ID of the |
                |                           |                  | AWS environment.              |
                +---------------------------+------------------+-------------------------------+
                | engine                    | $eq              | The database engine of this   |
                |                           |                  | resource. Possible values     |
                |                           |                  | include postgres and          |
                |                           |                  | mysql.                  For a |
                |                           |                  | full list of possible values, |
                |                           |                  | please refer to the           |
                |                           |                  | AWS documentation.            |
                +---------------------------+------------------+-------------------------------+
                | tags.id                   | $all             | The Clumio-assigned ID(s) of  |
                |                           |                  | AWS tag(s) applied to this    |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"tags.id":{"$all":["c |
                |                           |                  | 764b152-5819-11ea-bb9f-       |
                |                           |                  | b2e1c9a040ad","c764abb6-5819- |
                |                           |                  | 11ea-bb9f-b2e1c9a040ad"]}}    |
                |                           |                  | retrieves all RDS resources   |
                |                           |                  | that are associated with the  |
                |                           |                  | 2 AWS tags identified by      |
                |                           |                  | these IDs.                    |
                |                           |                  | If multiple tags are          |
                |                           |                  | specified, all of them must   |
                |                           |                  | be applied to the same RDS    |
                |                           |                  | resource.                     |
                +---------------------------+------------------+-------------------------------+
                | type                      | $in              | The type of this resource.    |
                |                           |                  | Possible values include       |
                |                           |                  | aws_rds_cluster and           |
                |                           |                  | aws_rds_instance. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"type":{"$in":["aws_r |
                |                           |                  | ds_cluster"]}} retrieves all  |
                |                           |                  | RDS resources that            |
                |                           |                  | are Aurora clusters.          |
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
                |                           |                  | retrieves only active RDS     |
                |                           |                  | resources. filter={"is_delete |
                |                           |                  | d":{"$in":["true","false"]}}  |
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
            return list_rds_resources_response.ListRdsResourcesResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/datasources/aws/rds-resources'

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'start': start,
            'sort': sort,
            'filter': api_helper.to_filter_query_str(
                filter, aws_rds_resources_types.ListAwsRdsResourcesV1FilterT
            ),
            'embed': embed,
            'lookback_days': lookback_days,
        }

        resp_instance: list_rds_resources_response.ListRdsResourcesResponse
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
            error_str = f'list_aws_rds_resources for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def read_aws_rds_resource(
        self,
        resource_id: str | None = None,
        lookback_days: int | None = None,
        embed: str | None = None,
        **kwargs,
    ) -> read_rds_resource_response.ReadRdsResourceResponse:
        """Returns a representation of the specified RDS resource.

        Args:
            resource_id:
                The Clumio-assigned ID of the resource.
            lookback_days:
                Calculate backup status for the last `lookback_days` days.
            embed:
                Embeds the details of an associated resource. Set the parameter to one of the
                following embeddable links to include additional details associated with the
                resource.

                +------------------------+-----------------------------------------------------+
                |    Embeddable link     |                     Description                     |
                +========================+=====================================================+
                | read-policy-definition | Embeds the definition of the policy associated with |
                |                        | the resource (if any).                              |
                +------------------------+-----------------------------------------------------+

        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return read_rds_resource_response.ReadRdsResourceResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/datasources/aws/rds-resources/{resource_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'resource_id': resource_id}
        )

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'lookback_days': lookback_days,
            'embed': embed,
        }

        resp_instance: read_rds_resource_response.ReadRdsResourceResponse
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
            error_str = f'read_aws_rds_resource for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance


class AwsRdsResourcesV1ControllerPaginator:
    """A Controller to access Endpoints for aws-rds-resources resource with pagination."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_aws_rds_resources(
        self,
        limit: int | None = None,
        start: str | None = None,
        sort: str | None = None,
        filter: (
            aws_rds_resources_types.ListAwsRdsResourcesV1FilterT
            | aws_rds_resources_types.ListAwsRdsResourcesV1FilterTypeDef
            | None
        ) = None,
        embed: str | None = None,
        lookback_days: int | None = None,
        **kwargs,
    ) -> Iterator[list_rds_resources_response.ListRdsResourcesResponse]:
        """Retrieve a list of RDS resources.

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

                +------------+---------------------------------------------------+
                | Sort Field |                    Description                    |
                +============+===================================================+
                | name       | Sorts the results by database name.               |
                +------------+---------------------------------------------------+
                | aws_region | Sorts the results by AWS region (e.g. us-east-1). |
                +------------+---------------------------------------------------+
                | size       | Sorts the results by size.                        |
                +------------+---------------------------------------------------+
                | engine     | Sorts the results by database engine.             |
                +------------+---------------------------------------------------+
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following
                table lists the supported filter fields for this resource and the filter
                conditions that can
                be applied on those fields:

                +---------------------------+------------------+-------------------------------+
                |           Field           | Filter Condition |          Description          |
                +===========================+==================+===============================+
                | asset_id                  | $in              | The Clumio-assigned IDs of    |
                |                           |                  | the RDS resources to return,  |
                |                           |                  | with other filters still      |
                |                           |                  | applied.                      |
                |                           |                  | For example,                  |
                |                           |                  | filter={"asset_id":{"$in":["c |
                |                           |                  | 764b152-5819-11ea-            |
                |                           |                  | bb9f-b2e1c9a040ad"]}}         |
                +---------------------------+------------------+-------------------------------+
                | resource_native_id        | $eq              | The AWS-assigned ID of this   |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"resource_native_id": |
                |                           |                  | {"$eq":"db-                   |
                |                           |                  | CRYU5ABKC4Y2IO3NZISYPIZNBA"}} |
                +---------------------------+------------------+-------------------------------+
                | name                      | $contains        | The AWS-assigned name of this |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"name":{"$contains":" |
                |                           |                  | dev"}} retrieves all RDS      |
                |                           |                  | resources with "dev" in       |
                |                           |                  | their name.                   |
                +---------------------------+------------------+-------------------------------+
                | account_native_id         | $eq              | The AWS-assigned ID of the    |
                |                           |                  | account to which this         |
                |                           |                  | resource belongs. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"account_native_id":{ |
                |                           |                  | "$eq":"789901323485"}}        |
                |                           |                  | retrieves RDS resources       |
                |                           |                  | across all regions in account |
                |                           |                  | 789901323485.                 |
                +---------------------------+------------------+-------------------------------+
                | environment_id            | $eq              | The Clumio-assigned ID of the |
                |                           |                  | AWS environment.              |
                +---------------------------+------------------+-------------------------------+
                | engine                    | $eq              | The database engine of this   |
                |                           |                  | resource. Possible values     |
                |                           |                  | include postgres and          |
                |                           |                  | mysql.                  For a |
                |                           |                  | full list of possible values, |
                |                           |                  | please refer to the           |
                |                           |                  | AWS documentation.            |
                +---------------------------+------------------+-------------------------------+
                | tags.id                   | $all             | The Clumio-assigned ID(s) of  |
                |                           |                  | AWS tag(s) applied to this    |
                |                           |                  | resource. For example,        |
                |                           |                  | filter={"tags.id":{"$all":["c |
                |                           |                  | 764b152-5819-11ea-bb9f-       |
                |                           |                  | b2e1c9a040ad","c764abb6-5819- |
                |                           |                  | 11ea-bb9f-b2e1c9a040ad"]}}    |
                |                           |                  | retrieves all RDS resources   |
                |                           |                  | that are associated with the  |
                |                           |                  | 2 AWS tags identified by      |
                |                           |                  | these IDs.                    |
                |                           |                  | If multiple tags are          |
                |                           |                  | specified, all of them must   |
                |                           |                  | be applied to the same RDS    |
                |                           |                  | resource.                     |
                +---------------------------+------------------+-------------------------------+
                | type                      | $in              | The type of this resource.    |
                |                           |                  | Possible values include       |
                |                           |                  | aws_rds_cluster and           |
                |                           |                  | aws_rds_instance. For         |
                |                           |                  | example,                      |
                |                           |                  | filter={"type":{"$in":["aws_r |
                |                           |                  | ds_cluster"]}} retrieves all  |
                |                           |                  | RDS resources that            |
                |                           |                  | are Aurora clusters.          |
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
                |                           |                  | retrieves only active RDS     |
                |                           |                  | resources. filter={"is_delete |
                |                           |                  | d":{"$in":["true","false"]}}  |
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
        controller = AwsRdsResourcesV1Controller(self.controller)
        while True:
            response = controller.list_aws_rds_resources(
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
