#
# Copyright 2023. Clumio, A Commvault Company.
#

import re
from typing import Any, Iterator
import urllib.parse

from clumioapi import api_helper
from clumioapi import sdk_version
from clumioapi.controllers import base_controller
from clumioapi.controllers.types import aws_s3_buckets_types
from clumioapi.exceptions import clumio_exception
from clumioapi.models import list_buckets_response
from clumioapi.models import read_bucket_response
import requests
import retrying


class AwsS3BucketsV1Controller:
    """A Controller to access Endpoints for aws-s3-buckets resource."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller
        self.client = self.controller.client
        self.headers = {
            'accept': 'application/api.clumio.aws-s3-buckets=v1+json',
            'x-clumio-organizationalunit-context': self.controller.config.organizational_unit_context,
            'x-clumio-api-client': 'clumio-python-sdk',
            'x-clumio-sdk-version': f'clumio-python-sdk:{sdk_version}',
        }
        if self.controller.config.custom_headers != None:
            self.headers.update(self.controller.config.custom_headers)

    def list_aws_s3_buckets(
        self,
        limit: int | None = None,
        start: str | None = None,
        sort: str | None = None,
        filter: (
            aws_s3_buckets_types.ListAwsS3BucketsV1FilterT
            | aws_s3_buckets_types.ListAwsS3BucketsV1FilterTypeDef
            | None
        ) = None,
        lookback_days: int | None = None,
        bucket_matcher: (
            aws_s3_buckets_types.ListAwsS3BucketsV1BucketMatcherT
            | aws_s3_buckets_types.ListAwsS3BucketsV1BucketMatcherTypeDef
            | None
        ) = None,
        **kwargs,
    ) -> list_buckets_response.ListBucketsResponse:
        """Returns a list of S3 buckets.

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

                +---------------------------+--------------------------------------------------+
                |        Sort Field         |                   Description                    |
                +===========================+==================================================+
                | name                      | Sorts the results by bucket name.                |
                +---------------------------+--------------------------------------------------+
                | aws_region                | Sorts the results by AWS region name (for        |
                |                           | example, us-east-1).                             |
                +---------------------------+--------------------------------------------------+
                | size_bytes                | Sorts the results by total bucket size in bytes. |
                +---------------------------+--------------------------------------------------+
                | object_count              | Sorts the results by the number of objects in    |
                |                           | the bucket.                                      |
                +---------------------------+--------------------------------------------------+
                | average_object_size_bytes | Sorts the results by average object size in      |
                |                           | bytes.                                           |
                +---------------------------+--------------------------------------------------+
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following
                table lists the supported filter fields for this resource and the filter
                conditions that can
                be applied on those fields:

                +-----------------------------+------------------+-----------------------------+
                |            Field            | Filter Condition |         Description         |
                +=============================+==================+=============================+
                | environment_id              | $eq              | The Clumio-assigned ID of   |
                |                             |                  | the AWS environment.        |
                +-----------------------------+------------------+-----------------------------+
                | name                        | $contains, $in   | The AWS-assigned name of    |
                |                             |                  | this resource to            |
                |                             |                  | conditionalize on. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"name":{"$contains" |
                |                             |                  | :"dev"}} retrieves all S3   |
                |                             |                  | buckets with "dev" in       |
                |                             |                  | their name. filter={"name": |
                |                             |                  | {"$in":["prod", "dev"]}}    |
                |                             |                  | retrieves only S3 buckets   |
                |                             |                  | with                        |
                |                             |                  | names that exactly match    |
                |                             |                  | "dev" or "prod"             |
                +-----------------------------+------------------+-----------------------------+
                | account_native_id           | $eq              |                             |
                | Deprecated                  |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | The AWS-assigned ID of the  |
                |                             |                  | AWS account. For example,   |
                |                             |                  | filter={"account_native_id" |
                |                             |                  | :{"$eq":"789901323485"}}    |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | aws_region Deprecated       | $eq, $in         |                             |
                |                             |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | The AWS region of a given   |
                |                             |                  | account to which this       |
                |                             |                  | resource belongs. For       |
                |                             |                  | example,                    |
                |                             |                  | filter={"aws_region":{"$eq" |
                |                             |                  | :"us-east-1"}}              |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | is_deleted                  | $eq,$in          | The deletion status of the  |
                |                             |                  | bucket. Set to "true" to    |
                |                             |                  | retrieve deleted buckets.   |
                |                             |                  | For                         |
                |                             |                  | example, filter={"is_delete |
                |                             |                  | d":{"$eq":true}}            |
                |                             |                  | filter={"is_deleted":{"$in" |
                |                             |                  | :["true","false"]}}         |
                +-----------------------------+------------------+-----------------------------+
                | tags.id                     | $all             | The Clumio-assigned ID(s)   |
                |                             |                  | of AWS tag(s) applied to    |
                |                             |                  | this resource. For example, |
                |                             |                  | filter={"tags.id":{"$all":[ |
                |                             |                  | "c764b152-5819-11ea-bb9f-   |
                |                             |                  | b2e1c9a040ad","c764abb6-    |
                |                             |                  | 5819-11ea-                  |
                |                             |                  | bb9f-b2e1c9a040ad"]}}       |
                |                             |                  | retrieves all S3 buckets    |
                |                             |                  | that are associated with    |
                |                             |                  | the 2 AWS tags identified   |
                |                             |                  | by these IDs. If            |
                |                             |                  | multiple tags are           |
                |                             |                  | specified, all of them must |
                |                             |                  | be applied to the same S3   |
                |                             |                  | bucket.                     |
                +-----------------------------+------------------+-----------------------------+
                | aws_tag Deprecated          | $in, $all        |                             |
                |                             |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | Denotes the AWS tags to     |
                |                             |                  | conditionalize on. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"aws_tag":{"$in":[{ |
                |                             |                  | "key":"Environment",        |
                |                             |                  | "value":"Prod"},            |
                |                             |                  | {"key":"Hello",             |
                |                             |                  | "value":"World"}]}}         |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | excluded_aws_tag Deprecated | $all             |                             |
                |                             |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | Denotes the AWS tags to     |
                |                             |                  | conditionalize against,     |
                |                             |                  | that assets cannot have.    |
                |                             |                  | For example,                |
                |                             |                  | filter={"excluded_aws_tag": |
                |                             |                  | {"$all":[{"key":"Environmen |
                |                             |                  | t", "value":"Prod"},        |
                |                             |                  | {"key":"Hello",             |
                |                             |                  | "value":"World"}]}}         |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | organizational_unit_id      | $in              | Denotes the organizational  |
                |                             |                  | unit IDs that can own the   |
                |                             |                  | assets that are returned.   |
                |                             |                  | For                         |
                |                             |                  | example,                    |
                |                             |                  | filter={"organizational_uni |
                |                             |                  | t_id":{"$in":["c764b152-    |
                |                             |                  | 5819-11ea-bb9f-             |
                |                             |                  | b2e1c9a040ad","c764abb6-    |
                |                             |                  | 5819-11ea-                  |
                |                             |                  | bb9f-b2e1c9a040ad"]}}       |
                +-----------------------------+------------------+-----------------------------+
                | asset_id                    | $in              | Denotes the asset IDs that  |
                |                             |                  | the results will be         |
                |                             |                  | constrained to, with other  |
                |                             |                  | filters still               |
                |                             |                  | applied. For example,       |
                |                             |                  | filter={"asset_id":{"$in":[ |
                |                             |                  | "c764b152-5819-11ea-bb9f-   |
                |                             |                  | b2e1c9a040ad","c764abb6-    |
                |                             |                  | 5819-11ea-                  |
                |                             |                  | bb9f-b2e1c9a040ad"]}}       |
                +-----------------------------+------------------+-----------------------------+
                | event_bridge_enabled        | $eq              | The AWS EventBridge status  |
                |                             |                  | for the S3 bucket required  |
                |                             |                  | for S3 continuous backup.   |
                |                             |                  | For                         |
                |                             |                  | example, filter={"event_bri |
                |                             |                  | dge_enabled":{"$eq":true}}  |
                +-----------------------------+------------------+-----------------------------+
                | is_versioning_enabled       | $eq              | The AWS Version status for  |
                |                             |                  | the S3 bucket. For example, |
                |                             |                  | filter={"is_versioning_enab |
                |                             |                  | led":{"$eq":true}}          |
                +-----------------------------+------------------+-----------------------------+
                | is_encryption_enabled       | $eq              | The AWS Encryption status   |
                |                             |                  | for the S3 bucket. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"is_encryption_enab |
                |                             |                  | led":{"$eq":true}}          |
                +-----------------------------+------------------+-----------------------------+
                | is_replication_enabled      | $eq              | The AWS Replication status  |
                |                             |                  | for the S3 bucket. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"is_replication_ena |
                |                             |                  | bled":{"$eq":true}}         |
                +-----------------------------+------------------+-----------------------------+
                | is_supported                | $eq              | The Clumio supported status |
                |                             |                  | for the S3 bucket. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"is_supported":{"$e |
                |                             |                  | q":true}}                   |
                +-----------------------------+------------------+-----------------------------+
                | is_active                   | $eq              | The Clumio status for the   |
                |                             |                  | S3 bucket - whether its     |
                |                             |                  | information has been        |
                |                             |                  | updated within              |
                |                             |                  | the last 5 days. For        |
                |                             |                  | example, filter={"is_active |
                |                             |                  | ":{"$eq":true}}             |
                +-----------------------------+------------------+-----------------------------+
                | protection_method           | $eq, $in         | The applied protection      |
                |                             |                  | method for the S3 bucket.   |
                |                             |                  | Returns if any protection   |
                |                             |                  | group is                    |
                |                             |                  | protected by the specified  |
                |                             |                  | protection method. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"protection_method" |
                |                             |                  | :{"$eq":"securevault"}}     |
                |                             |                  | Possible values include:    |
                |                             |                  | 'securevault', 'backtrack', |
                |                             |                  | 'none'                      |
                +-----------------------------+------------------+-----------------------------+
                | backup_status               | $in              | Aggregated S3 bucket backup |
                |                             |                  | status. Requires            |
                |                             |                  | lookback_days.              |
                |                             |                  | For example,                |
                |                             |                  | filter={"backup_status":{"$ |
                |                             |                  | in":["failure"]}}&lookback_ |
                |                             |                  | days=7                      |
                |                             |                  | Possible values include:    |
                |                             |                  | 'success',                  |
                |                             |                  | 'partial_success',          |
                |                             |                  | 'failure', 'no_backup'.     |
                |                             |                  | Requests matching more than |
                |                             |                  | 5000 buckets must be        |
                |                             |                  | narrowed by other filters.  |
                +-----------------------------+------------------+-----------------------------+

                For more information about filtering, refer to the Filtering section
                of this guide.

                The bucket_matcher query parameter is a JSON-encoded expression selecting S3
                buckets.
                Conditions on different fields are combined with AND. Each account or region
                condition accepts
                at most one inclusion operator (`$eq` or `$in`) and one exclusion operator
                (`$not_eq` or `$not_in`),
                also combined with AND. `$eq` and `$not_eq` take a string; `$in` and `$not_in`
                take a list of strings.
                For AWS tags, `$eq`, `$not_eq`, `$contains`, and `$not_contains` take a
                key/value object;
                the other operators take a list of key/value objects.
                For example, this expression excludes one account and one region:
                bucket_matcher={"aws_account_native_id":{"$not_eq":"111111111111"},
                "aws_region":{"$not_in":["us-west-2"]}}

                +--------------------------+-------------------------+-------------------------+
                |          Field           |     Rule Condition      |       Description       |
                +==========================+=========================+=========================+
                | aws_tag                  | $eq, $not_eq,           | Supports filtering by   |
                |                          | $contains,              | AWS tag(s) using the    |
                |                          | $not_contains, $all,    | following operators.    |
                |                          | $not_all, $in, $not_in  | For example,            |
                |                          |                         |                         |
                |                          |                         | {"aws_tag":{"$eq":{"key |
                |                          |                         | ":"Environment",        |
                |                          |                         | "value":"Prod"}}}       |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_account_native_id    | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | accounts by native      |
                |                          |                         | account ID. For         |
                |                          |                         | example,                |
                |                          |                         |                         |
                |                          |                         | {"aws_account_native_id |
                |                          |                         | ":{"$not_eq":"111111111 |
                |                          |                         | 111"}}                  |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | account_native_idDepreca | $eq, $in, $not_eq,      | Legacy alias for        |
                | ted                      | $not_in                 | aws_account_native_id   |
                |                          |                         | with identical          |
                |                          |                         | behavior.               |
                |                          |                         | Specify only one        |
                |                          |                         | account field name in a |
                |                          |                         | rule. For example,      |
                |                          |                         |                         |
                |                          |                         | {"account_native_id":{" |
                |                          |                         | $not_in":["111111111111 |
                |                          |                         | "]}}                    |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_region               | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | regions. For example,   |
                |                          |                         |                         |
                |                          |                         | {"aws_region":{"$in":[" |
                |                          |                         | us-west-2","us-         |
                |                          |                         | east-1"],"$not_eq":"us- |
                |                          |                         | west-2"}}               |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
            lookback_days:
                The number of days to use for the backup status lookback window. Required when
                the
                backup_status filter is set. Must be greater than 0 and at most 60.
            bucket_matcher:
                The bucket_matcher query parameter is a JSON-encoded expression selecting S3
                buckets.
                Conditions on different fields are combined with AND. Each account or region
                condition accepts
                at most one inclusion operator (`$eq` or `$in`) and one exclusion operator
                (`$not_eq` or `$not_in`),
                also combined with AND. `$eq` and `$not_eq` take a string; `$in` and `$not_in`
                take a list of strings.
                For AWS tags, `$eq`, `$not_eq`, `$contains`, and `$not_contains` take a
                key/value object;
                the other operators take a list of key/value objects.
                For example, this expression excludes one account and one region:
                bucket_matcher={"aws_account_native_id":{"$not_eq":"111111111111"},
                "aws_region":{"$not_in":["us-west-2"]}}

                +--------------------------+-------------------------+-------------------------+
                |          Field           |     Rule Condition      |       Description       |
                +==========================+=========================+=========================+
                | aws_tag                  | $eq, $not_eq,           | Supports filtering by   |
                |                          | $contains,              | AWS tag(s) using the    |
                |                          | $not_contains, $all,    | following operators.    |
                |                          | $not_all, $in, $not_in  | For example,            |
                |                          |                         |                         |
                |                          |                         | {"aws_tag":{"$eq":{"key |
                |                          |                         | ":"Environment",        |
                |                          |                         | "value":"Prod"}}}       |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_account_native_id    | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | accounts by native      |
                |                          |                         | account ID. For         |
                |                          |                         | example,                |
                |                          |                         |                         |
                |                          |                         | {"aws_account_native_id |
                |                          |                         | ":{"$not_eq":"111111111 |
                |                          |                         | 111"}}                  |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | account_native_idDepreca | $eq, $in, $not_eq,      | Legacy alias for        |
                | ted                      | $not_in                 | aws_account_native_id   |
                |                          |                         | with identical          |
                |                          |                         | behavior.               |
                |                          |                         | Specify only one        |
                |                          |                         | account field name in a |
                |                          |                         | rule. For example,      |
                |                          |                         |                         |
                |                          |                         | {"account_native_id":{" |
                |                          |                         | $not_in":["111111111111 |
                |                          |                         | "]}}                    |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_region               | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | regions. For example,   |
                |                          |                         |                         |
                |                          |                         | {"aws_region":{"$in":[" |
                |                          |                         | us-west-2","us-         |
                |                          |                         | east-1"],"$not_eq":"us- |
                |                          |                         | west-2"}}               |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return list_buckets_response.ListBucketsResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/datasources/aws/s3-buckets'

        _query_parameters: dict[str, Any] = {}
        _query_parameters = {
            'limit': limit,
            'start': start,
            'sort': sort,
            'filter': api_helper.to_filter_query_str(
                filter, aws_s3_buckets_types.ListAwsS3BucketsV1FilterT
            ),
            'lookback_days': lookback_days,
            'bucket_matcher': api_helper.to_filter_query_str(
                bucket_matcher, aws_s3_buckets_types.ListAwsS3BucketsV1BucketMatcherT
            ),
        }

        resp_instance: list_buckets_response.ListBucketsResponse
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
            error_str = f'list_aws_s3_buckets for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance

    def read_aws_s3_bucket(
        self, bucket_id: str | None = None, **kwargs
    ) -> read_bucket_response.ReadBucketResponse:
        """Returns a representation of the specified S3 bucket.

        Args:
            bucket_id:
                Performs the operation on the Bucket with the specified ID.
        """

        def get_instance_from_response(resp: requests.Response) -> Any:
            return read_bucket_response.ReadBucketResponse.from_response(resp)

        # Prepare query URL
        _url_path = '/datasources/aws/s3-buckets/{bucket_id}'
        _url_path = api_helper.append_url_with_template_parameters(
            _url_path, {'bucket_id': bucket_id}
        )

        _query_parameters: dict[str, Any] = {}

        resp_instance: read_bucket_response.ReadBucketResponse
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
            error_str = f'read_aws_s3_bucket for url {urllib.parse.unquote(resp.url)} failed.'
            raise clumio_exception.ClumioException(error_str, resp=resp)

        resp_instance = get_instance_from_response(resp)

        return resp_instance


class AwsS3BucketsV1ControllerPaginator:
    """A Controller to access Endpoints for aws-s3-buckets resource with pagination."""

    def __init__(self, controller: base_controller.BaseController) -> None:
        self.controller = controller

    @retrying.retry(
        retry_on_exception=requests.exceptions.ConnectionError,
        wait_exponential_multiplier=2000,
        stop_max_attempt_number=5,
    )
    def list_aws_s3_buckets(
        self,
        limit: int | None = None,
        start: str | None = None,
        sort: str | None = None,
        filter: (
            aws_s3_buckets_types.ListAwsS3BucketsV1FilterT
            | aws_s3_buckets_types.ListAwsS3BucketsV1FilterTypeDef
            | None
        ) = None,
        lookback_days: int | None = None,
        bucket_matcher: (
            aws_s3_buckets_types.ListAwsS3BucketsV1BucketMatcherT
            | aws_s3_buckets_types.ListAwsS3BucketsV1BucketMatcherTypeDef
            | None
        ) = None,
        **kwargs,
    ) -> Iterator[list_buckets_response.ListBucketsResponse]:
        """Returns a list of S3 buckets.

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

                +---------------------------+--------------------------------------------------+
                |        Sort Field         |                   Description                    |
                +===========================+==================================================+
                | name                      | Sorts the results by bucket name.                |
                +---------------------------+--------------------------------------------------+
                | aws_region                | Sorts the results by AWS region name (for        |
                |                           | example, us-east-1).                             |
                +---------------------------+--------------------------------------------------+
                | size_bytes                | Sorts the results by total bucket size in bytes. |
                +---------------------------+--------------------------------------------------+
                | object_count              | Sorts the results by the number of objects in    |
                |                           | the bucket.                                      |
                +---------------------------+--------------------------------------------------+
                | average_object_size_bytes | Sorts the results by average object size in      |
                |                           | bytes.                                           |
                +---------------------------+--------------------------------------------------+
            filter:
                Narrows down the results to only the items that satisfy the filter criteria. The
                following
                table lists the supported filter fields for this resource and the filter
                conditions that can
                be applied on those fields:

                +-----------------------------+------------------+-----------------------------+
                |            Field            | Filter Condition |         Description         |
                +=============================+==================+=============================+
                | environment_id              | $eq              | The Clumio-assigned ID of   |
                |                             |                  | the AWS environment.        |
                +-----------------------------+------------------+-----------------------------+
                | name                        | $contains, $in   | The AWS-assigned name of    |
                |                             |                  | this resource to            |
                |                             |                  | conditionalize on. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"name":{"$contains" |
                |                             |                  | :"dev"}} retrieves all S3   |
                |                             |                  | buckets with "dev" in       |
                |                             |                  | their name. filter={"name": |
                |                             |                  | {"$in":["prod", "dev"]}}    |
                |                             |                  | retrieves only S3 buckets   |
                |                             |                  | with                        |
                |                             |                  | names that exactly match    |
                |                             |                  | "dev" or "prod"             |
                +-----------------------------+------------------+-----------------------------+
                | account_native_id           | $eq              |                             |
                | Deprecated                  |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | The AWS-assigned ID of the  |
                |                             |                  | AWS account. For example,   |
                |                             |                  | filter={"account_native_id" |
                |                             |                  | :{"$eq":"789901323485"}}    |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | aws_region Deprecated       | $eq, $in         |                             |
                |                             |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | The AWS region of a given   |
                |                             |                  | account to which this       |
                |                             |                  | resource belongs. For       |
                |                             |                  | example,                    |
                |                             |                  | filter={"aws_region":{"$eq" |
                |                             |                  | :"us-east-1"}}              |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | is_deleted                  | $eq,$in          | The deletion status of the  |
                |                             |                  | bucket. Set to "true" to    |
                |                             |                  | retrieve deleted buckets.   |
                |                             |                  | For                         |
                |                             |                  | example, filter={"is_delete |
                |                             |                  | d":{"$eq":true}}            |
                |                             |                  | filter={"is_deleted":{"$in" |
                |                             |                  | :["true","false"]}}         |
                +-----------------------------+------------------+-----------------------------+
                | tags.id                     | $all             | The Clumio-assigned ID(s)   |
                |                             |                  | of AWS tag(s) applied to    |
                |                             |                  | this resource. For example, |
                |                             |                  | filter={"tags.id":{"$all":[ |
                |                             |                  | "c764b152-5819-11ea-bb9f-   |
                |                             |                  | b2e1c9a040ad","c764abb6-    |
                |                             |                  | 5819-11ea-                  |
                |                             |                  | bb9f-b2e1c9a040ad"]}}       |
                |                             |                  | retrieves all S3 buckets    |
                |                             |                  | that are associated with    |
                |                             |                  | the 2 AWS tags identified   |
                |                             |                  | by these IDs. If            |
                |                             |                  | multiple tags are           |
                |                             |                  | specified, all of them must |
                |                             |                  | be applied to the same S3   |
                |                             |                  | bucket.                     |
                +-----------------------------+------------------+-----------------------------+
                | aws_tag Deprecated          | $in, $all        |                             |
                |                             |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | Denotes the AWS tags to     |
                |                             |                  | conditionalize on. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"aws_tag":{"$in":[{ |
                |                             |                  | "key":"Environment",        |
                |                             |                  | "value":"Prod"},            |
                |                             |                  | {"key":"Hello",             |
                |                             |                  | "value":"World"}]}}         |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | excluded_aws_tag Deprecated | $all             |                             |
                |                             |                  | This field will be          |
                |                             |                  | deprecated. Use             |
                |                             |                  | bucket_matcher filter       |
                |                             |                  | instead.                    |
                |                             |                  | Denotes the AWS tags to     |
                |                             |                  | conditionalize against,     |
                |                             |                  | that assets cannot have.    |
                |                             |                  | For example,                |
                |                             |                  | filter={"excluded_aws_tag": |
                |                             |                  | {"$all":[{"key":"Environmen |
                |                             |                  | t", "value":"Prod"},        |
                |                             |                  | {"key":"Hello",             |
                |                             |                  | "value":"World"}]}}         |
                |                             |                  |                             |
                +-----------------------------+------------------+-----------------------------+
                | organizational_unit_id      | $in              | Denotes the organizational  |
                |                             |                  | unit IDs that can own the   |
                |                             |                  | assets that are returned.   |
                |                             |                  | For                         |
                |                             |                  | example,                    |
                |                             |                  | filter={"organizational_uni |
                |                             |                  | t_id":{"$in":["c764b152-    |
                |                             |                  | 5819-11ea-bb9f-             |
                |                             |                  | b2e1c9a040ad","c764abb6-    |
                |                             |                  | 5819-11ea-                  |
                |                             |                  | bb9f-b2e1c9a040ad"]}}       |
                +-----------------------------+------------------+-----------------------------+
                | asset_id                    | $in              | Denotes the asset IDs that  |
                |                             |                  | the results will be         |
                |                             |                  | constrained to, with other  |
                |                             |                  | filters still               |
                |                             |                  | applied. For example,       |
                |                             |                  | filter={"asset_id":{"$in":[ |
                |                             |                  | "c764b152-5819-11ea-bb9f-   |
                |                             |                  | b2e1c9a040ad","c764abb6-    |
                |                             |                  | 5819-11ea-                  |
                |                             |                  | bb9f-b2e1c9a040ad"]}}       |
                +-----------------------------+------------------+-----------------------------+
                | event_bridge_enabled        | $eq              | The AWS EventBridge status  |
                |                             |                  | for the S3 bucket required  |
                |                             |                  | for S3 continuous backup.   |
                |                             |                  | For                         |
                |                             |                  | example, filter={"event_bri |
                |                             |                  | dge_enabled":{"$eq":true}}  |
                +-----------------------------+------------------+-----------------------------+
                | is_versioning_enabled       | $eq              | The AWS Version status for  |
                |                             |                  | the S3 bucket. For example, |
                |                             |                  | filter={"is_versioning_enab |
                |                             |                  | led":{"$eq":true}}          |
                +-----------------------------+------------------+-----------------------------+
                | is_encryption_enabled       | $eq              | The AWS Encryption status   |
                |                             |                  | for the S3 bucket. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"is_encryption_enab |
                |                             |                  | led":{"$eq":true}}          |
                +-----------------------------+------------------+-----------------------------+
                | is_replication_enabled      | $eq              | The AWS Replication status  |
                |                             |                  | for the S3 bucket. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"is_replication_ena |
                |                             |                  | bled":{"$eq":true}}         |
                +-----------------------------+------------------+-----------------------------+
                | is_supported                | $eq              | The Clumio supported status |
                |                             |                  | for the S3 bucket. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"is_supported":{"$e |
                |                             |                  | q":true}}                   |
                +-----------------------------+------------------+-----------------------------+
                | is_active                   | $eq              | The Clumio status for the   |
                |                             |                  | S3 bucket - whether its     |
                |                             |                  | information has been        |
                |                             |                  | updated within              |
                |                             |                  | the last 5 days. For        |
                |                             |                  | example, filter={"is_active |
                |                             |                  | ":{"$eq":true}}             |
                +-----------------------------+------------------+-----------------------------+
                | protection_method           | $eq, $in         | The applied protection      |
                |                             |                  | method for the S3 bucket.   |
                |                             |                  | Returns if any protection   |
                |                             |                  | group is                    |
                |                             |                  | protected by the specified  |
                |                             |                  | protection method. For      |
                |                             |                  | example,                    |
                |                             |                  | filter={"protection_method" |
                |                             |                  | :{"$eq":"securevault"}}     |
                |                             |                  | Possible values include:    |
                |                             |                  | 'securevault', 'backtrack', |
                |                             |                  | 'none'                      |
                +-----------------------------+------------------+-----------------------------+
                | backup_status               | $in              | Aggregated S3 bucket backup |
                |                             |                  | status. Requires            |
                |                             |                  | lookback_days.              |
                |                             |                  | For example,                |
                |                             |                  | filter={"backup_status":{"$ |
                |                             |                  | in":["failure"]}}&lookback_ |
                |                             |                  | days=7                      |
                |                             |                  | Possible values include:    |
                |                             |                  | 'success',                  |
                |                             |                  | 'partial_success',          |
                |                             |                  | 'failure', 'no_backup'.     |
                |                             |                  | Requests matching more than |
                |                             |                  | 5000 buckets must be        |
                |                             |                  | narrowed by other filters.  |
                +-----------------------------+------------------+-----------------------------+

                For more information about filtering, refer to the Filtering section
                of this guide.

                The bucket_matcher query parameter is a JSON-encoded expression selecting S3
                buckets.
                Conditions on different fields are combined with AND. Each account or region
                condition accepts
                at most one inclusion operator (`$eq` or `$in`) and one exclusion operator
                (`$not_eq` or `$not_in`),
                also combined with AND. `$eq` and `$not_eq` take a string; `$in` and `$not_in`
                take a list of strings.
                For AWS tags, `$eq`, `$not_eq`, `$contains`, and `$not_contains` take a
                key/value object;
                the other operators take a list of key/value objects.
                For example, this expression excludes one account and one region:
                bucket_matcher={"aws_account_native_id":{"$not_eq":"111111111111"},
                "aws_region":{"$not_in":["us-west-2"]}}

                +--------------------------+-------------------------+-------------------------+
                |          Field           |     Rule Condition      |       Description       |
                +==========================+=========================+=========================+
                | aws_tag                  | $eq, $not_eq,           | Supports filtering by   |
                |                          | $contains,              | AWS tag(s) using the    |
                |                          | $not_contains, $all,    | following operators.    |
                |                          | $not_all, $in, $not_in  | For example,            |
                |                          |                         |                         |
                |                          |                         | {"aws_tag":{"$eq":{"key |
                |                          |                         | ":"Environment",        |
                |                          |                         | "value":"Prod"}}}       |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_account_native_id    | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | accounts by native      |
                |                          |                         | account ID. For         |
                |                          |                         | example,                |
                |                          |                         |                         |
                |                          |                         | {"aws_account_native_id |
                |                          |                         | ":{"$not_eq":"111111111 |
                |                          |                         | 111"}}                  |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | account_native_idDepreca | $eq, $in, $not_eq,      | Legacy alias for        |
                | ted                      | $not_in                 | aws_account_native_id   |
                |                          |                         | with identical          |
                |                          |                         | behavior.               |
                |                          |                         | Specify only one        |
                |                          |                         | account field name in a |
                |                          |                         | rule. For example,      |
                |                          |                         |                         |
                |                          |                         | {"account_native_id":{" |
                |                          |                         | $not_in":["111111111111 |
                |                          |                         | "]}}                    |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_region               | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | regions. For example,   |
                |                          |                         |                         |
                |                          |                         | {"aws_region":{"$in":[" |
                |                          |                         | us-west-2","us-         |
                |                          |                         | east-1"],"$not_eq":"us- |
                |                          |                         | west-2"}}               |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
            lookback_days:
                The number of days to use for the backup status lookback window. Required when
                the
                backup_status filter is set. Must be greater than 0 and at most 60.
            bucket_matcher:
                The bucket_matcher query parameter is a JSON-encoded expression selecting S3
                buckets.
                Conditions on different fields are combined with AND. Each account or region
                condition accepts
                at most one inclusion operator (`$eq` or `$in`) and one exclusion operator
                (`$not_eq` or `$not_in`),
                also combined with AND. `$eq` and `$not_eq` take a string; `$in` and `$not_in`
                take a list of strings.
                For AWS tags, `$eq`, `$not_eq`, `$contains`, and `$not_contains` take a
                key/value object;
                the other operators take a list of key/value objects.
                For example, this expression excludes one account and one region:
                bucket_matcher={"aws_account_native_id":{"$not_eq":"111111111111"},
                "aws_region":{"$not_in":["us-west-2"]}}

                +--------------------------+-------------------------+-------------------------+
                |          Field           |     Rule Condition      |       Description       |
                +==========================+=========================+=========================+
                | aws_tag                  | $eq, $not_eq,           | Supports filtering by   |
                |                          | $contains,              | AWS tag(s) using the    |
                |                          | $not_contains, $all,    | following operators.    |
                |                          | $not_all, $in, $not_in  | For example,            |
                |                          |                         |                         |
                |                          |                         | {"aws_tag":{"$eq":{"key |
                |                          |                         | ":"Environment",        |
                |                          |                         | "value":"Prod"}}}       |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_account_native_id    | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | accounts by native      |
                |                          |                         | account ID. For         |
                |                          |                         | example,                |
                |                          |                         |                         |
                |                          |                         | {"aws_account_native_id |
                |                          |                         | ":{"$not_eq":"111111111 |
                |                          |                         | 111"}}                  |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | account_native_idDepreca | $eq, $in, $not_eq,      | Legacy alias for        |
                | ted                      | $not_in                 | aws_account_native_id   |
                |                          |                         | with identical          |
                |                          |                         | behavior.               |
                |                          |                         | Specify only one        |
                |                          |                         | account field name in a |
                |                          |                         | rule. For example,      |
                |                          |                         |                         |
                |                          |                         | {"account_native_id":{" |
                |                          |                         | $not_in":["111111111111 |
                |                          |                         | "]}}                    |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
                | aws_region               | $eq, $in, $not_eq,      | Matches or excludes AWS |
                |                          | $not_in                 | regions. For example,   |
                |                          |                         |                         |
                |                          |                         | {"aws_region":{"$in":[" |
                |                          |                         | us-west-2","us-         |
                |                          |                         | east-1"],"$not_eq":"us- |
                |                          |                         | west-2"}}               |
                |                          |                         |                         |
                |                          |                         |                         |
                +--------------------------+-------------------------+-------------------------+
        """
        controller = AwsS3BucketsV1Controller(self.controller)
        while True:
            response = controller.list_aws_s3_buckets(
                limit=limit,
                start=start,
                sort=sort,
                filter=filter,
                lookback_days=lookback_days,
                bucket_matcher=bucket_matcher,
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
