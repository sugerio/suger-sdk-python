# OracleUsageRecordSubmission


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**currency_code** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**marketplace_offer_id** | **str** |  | [optional] 
**time_usage_ended** | **str** |  | [optional] 
**time_usage_started** | **str** |  | [optional] 
**usage_dimension_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_usage_record_submission import OracleUsageRecordSubmission

# TODO update the JSON string below
json = "{}"
# create an instance of OracleUsageRecordSubmission from a JSON string
oracle_usage_record_submission_instance = OracleUsageRecordSubmission.from_json(json)
# print the JSON string representation of the object
print(OracleUsageRecordSubmission.to_json())

# convert the object into a dict
oracle_usage_record_submission_dict = oracle_usage_record_submission_instance.to_dict()
# create an instance of OracleUsageRecordSubmission from a dict
oracle_usage_record_submission_from_dict = OracleUsageRecordSubmission.from_dict(oracle_usage_record_submission_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


