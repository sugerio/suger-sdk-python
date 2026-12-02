# TypesUsageRecord


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_aws_account_id** | **str** | The CustomerAWSAccountId parameter specifies the AWS account ID of the buyer.  For existing integrations, to access your CustomerIdentifier to CustomerAWSAccountId mapping, see [Account Feeds].  [Account Feeds]: https://docs.aws.amazon.com/marketplace/latest/userguide/data-feed-account.html | [optional] 
**customer_identifier** | **str** | The CustomerIdentifier is obtained through the ResolveCustomer operation and represents an individual buyer in your application. | [optional] 
**dimension** | **str** | During the process of registering a product on Amazon Web Services Marketplace, dimensions are specified. These represent different units of value in your application.  This member is required. | [optional] 
**license_arn** | **str** | The LicenseArn is a unique identifier for a specific granted license. These are used for software purchased through Amazon Web Services Marketplace.  To access your CustomerAWSAccountId and LicenseArn mapping, visit [Agreements Feeds].  [Agreements Feeds]: https://docs.aws.amazon.com/marketplace/latest/userguide/data-feed-agreements.html | [optional] 
**quantity** | **int** | The quantity of usage consumed by the customer for the given dimension and time. Defaults to 0 if not specified. | [optional] 
**timestamp** | **str** | Timestamp, in UTC, for which the usage is being reported.  Your application can meter usage for up to six hours in the past. Make sure the timestamp value is not before the start of the software usage.  This member is required. | [optional] 
**usage_allocations** | [**List[TypesUsageAllocation]**](TypesUsageAllocation.md) | The set of UsageAllocations to submit. The sum of all UsageAllocation quantities must equal the Quantity of the UsageRecord . | [optional] 

## Example

```python
from suger_sdk_python.models.types_usage_record import TypesUsageRecord

# TODO update the JSON string below
json = "{}"
# create an instance of TypesUsageRecord from a JSON string
types_usage_record_instance = TypesUsageRecord.from_json(json)
# print the JSON string representation of the object
print(TypesUsageRecord.to_json())

# convert the object into a dict
types_usage_record_dict = types_usage_record_instance.to_dict()
# create an instance of TypesUsageRecord from a dict
types_usage_record_from_dict = TypesUsageRecord.from_dict(types_usage_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


