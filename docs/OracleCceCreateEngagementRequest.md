# OracleCceCreateEngagementRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commercial_lines** | [**List[OracleCceCommercialLineInput]**](OracleCceCommercialLineInput.md) |  | [optional] 
**contacts** | [**List[OracleCceContactInput]**](OracleCceContactInput.md) |  | [optional] 
**customer** | [**OracleCceCustomer**](OracleCceCustomer.md) |  | [optional] 
**engagement_category** | **str** |  | [optional] 
**engagement_name** | **str** |  | [optional] 
**estimated_close_date** | **str** | EstimatedCloseDate is a calendar day, YYYY-MM-DD. | [optional] 
**integration_provider** | **str** |  | [optional] 
**partner_program** | **str** |  | [optional] 
**references** | [**List[OracleCceReference]**](OracleCceReference.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_create_engagement_request import OracleCceCreateEngagementRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceCreateEngagementRequest from a JSON string
oracle_cce_create_engagement_request_instance = OracleCceCreateEngagementRequest.from_json(json)
# print the JSON string representation of the object
print(OracleCceCreateEngagementRequest.to_json())

# convert the object into a dict
oracle_cce_create_engagement_request_dict = oracle_cce_create_engagement_request_instance.to_dict()
# create an instance of OracleCceCreateEngagementRequest from a dict
oracle_cce_create_engagement_request_from_dict = OracleCceCreateEngagementRequest.from_dict(oracle_cce_create_engagement_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


