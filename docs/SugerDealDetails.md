# SugerDealDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**closing_date_time** | **datetime** |  | [optional] 
**customer_business_problem** | **str** |  | [optional] 
**deal_value_amount** | **float** |  | [optional] 
**deal_value_currency** | **str** | DealValueCurrency is the ISO 4217 currency code (e.g., \&quot;USD\&quot;, \&quot;EUR\&quot;, \&quot;GBP\&quot;). | [optional] 
**delivery_model** | **List[str]** |  | [optional] 
**name** | **str** |  | [optional] 
**target_close_date** | **datetime** |  | [optional] 
**use_case** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_deal_details import SugerDealDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SugerDealDetails from a JSON string
suger_deal_details_instance = SugerDealDetails.from_json(json)
# print the JSON string representation of the object
print(SugerDealDetails.to_json())

# convert the object into a dict
suger_deal_details_dict = suger_deal_details_instance.to_dict()
# create an instance of SugerDealDetails from a dict
suger_deal_details_from_dict = SugerDealDetails.from_dict(suger_deal_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


