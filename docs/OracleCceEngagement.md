# OracleCceEngagement


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**audit** | [**OracleCceAudit**](OracleCceAudit.md) |  | [optional] 
**cce_status** | [**OracleCceStatus**](OracleCceStatus.md) |  | [optional] 
**commercial_lines** | [**List[OracleCceCommercialLine]**](OracleCceCommercialLine.md) |  | [optional] 
**contacts** | [**List[OracleCceContact]**](OracleCceContact.md) |  | [optional] 
**customer** | [**OracleCceCustomer**](OracleCceCustomer.md) |  | [optional] 
**engagement_category** | **str** |  | [optional] 
**engagement_id** | **str** |  | [optional] 
**engagement_name** | **str** |  | [optional] 
**estimated_close_date** | **str** |  | [optional] 
**integration_provider** | **str** |  | [optional] 
**partner_program** | **str** |  | [optional] 
**partner_status** | [**OracleCceStatus**](OracleCceStatus.md) |  | [optional] 
**primary_partner_name** | **str** |  | [optional] 
**references** | [**List[OracleCceReference]**](OracleCceReference.md) |  | [optional] 
**sharing** | [**OracleCceSharing**](OracleCceSharing.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_engagement import OracleCceEngagement

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceEngagement from a JSON string
oracle_cce_engagement_instance = OracleCceEngagement.from_json(json)
# print the JSON string representation of the object
print(OracleCceEngagement.to_json())

# convert the object into a dict
oracle_cce_engagement_dict = oracle_cce_engagement_instance.to_dict()
# create an instance of OracleCceEngagement from a dict
oracle_cce_engagement_from_dict = OracleCceEngagement.from_dict(oracle_cce_engagement_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


