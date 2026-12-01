# SugerCustomerInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | [**SugerAddress**](SugerAddress.md) |  | [optional] 
**company_name** | **str** |  | [optional] 
**contact** | [**SugerCustomerContact**](SugerCustomerContact.md) | Contact is the person at the customer the deal is about. Like the rest of CustomerInfo it is on every copy and the Seller copy is the source of truth. It is shown in notifications but is never a recipient, and it is never sent to a cloud marketplace. | [optional] 
**country** | **str** | Country is the ISO 3166-1 alpha-2 country code (e.g., \&quot;US\&quot;, \&quot;CA\&quot;, \&quot;GB\&quot;). | [optional] 
**industry** | **str** |  | [optional] 
**website** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_customer_info import SugerCustomerInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCustomerInfo from a JSON string
suger_customer_info_instance = SugerCustomerInfo.from_json(json)
# print the JSON string representation of the object
print(SugerCustomerInfo.to_json())

# convert the object into a dict
suger_customer_info_dict = suger_customer_info_instance.to_dict()
# create an instance of SugerCustomerInfo from a dict
suger_customer_info_from_dict = SugerCustomerInfo.from_dict(suger_customer_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


