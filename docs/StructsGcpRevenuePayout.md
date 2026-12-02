# StructsGcpRevenuePayout


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**foreign_exchange_rate** | **float** |  | [optional] 
**report_month** | **str** |  | [optional] 
**source_record_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_gcp_revenue_payout import StructsGcpRevenuePayout

# TODO update the JSON string below
json = "{}"
# create an instance of StructsGcpRevenuePayout from a JSON string
structs_gcp_revenue_payout_instance = StructsGcpRevenuePayout.from_json(json)
# print the JSON string representation of the object
print(StructsGcpRevenuePayout.to_json())

# convert the object into a dict
structs_gcp_revenue_payout_dict = structs_gcp_revenue_payout_instance.to_dict()
# create an instance of StructsGcpRevenuePayout from a dict
structs_gcp_revenue_payout_from_dict = StructsGcpRevenuePayout.from_dict(structs_gcp_revenue_payout_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


