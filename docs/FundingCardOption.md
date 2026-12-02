# FundingCardOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**has_cached_response** | **bool** | HasCachedResponse reports that this card has already been answered for this caller, so asking for it will not cost another AWS round trip. | [optional] 
**label** | **str** |  | [optional] 
**trigger_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.funding_card_option import FundingCardOption

# TODO update the JSON string below
json = "{}"
# create an instance of FundingCardOption from a JSON string
funding_card_option_instance = FundingCardOption.from_json(json)
# print the JSON string representation of the object
print(FundingCardOption.to_json())

# convert the object into a dict
funding_card_option_dict = funding_card_option_instance.to_dict()
# create an instance of FundingCardOption from a dict
funding_card_option_from_dict = FundingCardOption.from_dict(funding_card_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


