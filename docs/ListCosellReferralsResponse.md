# ListCosellReferralsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[OrmCosellReferral]**](OrmCosellReferral.md) |  | [optional] 
**page_number** | **int** |  | [optional] 
**page_size** | **int** |  | [optional] 
**total_count** | **int** | TotalCount is the number of matching rows, counted up to orm.ListCountCap. When TotalCountCapped is true it is that cap rather than the real total. | [optional] 
**total_count_capped** | **bool** | TotalCountCapped reports that more rows match than TotalCount says: the count stopped at orm.ListCountCap because an exact total costs a full scan of everything the filter matches. Clients should present TotalCount as a lower bound (\&quot;10,000+\&quot;) when this is set. Omitted when false, so clients that predate the field are unaffected. | [optional] 

## Example

```python
from suger_sdk_python.models.list_cosell_referrals_response import ListCosellReferralsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListCosellReferralsResponse from a JSON string
list_cosell_referrals_response_instance = ListCosellReferralsResponse.from_json(json)
# print the JSON string representation of the object
print(ListCosellReferralsResponse.to_json())

# convert the object into a dict
list_cosell_referrals_response_dict = list_cosell_referrals_response_instance.to_dict()
# create an instance of ListCosellReferralsResponse from a dict
list_cosell_referrals_response_from_dict = ListCosellReferralsResponse.from_dict(list_cosell_referrals_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


