# OfferFillerConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | [**Partner**](Partner.md) |  | [optional] 
**mapping_info** | [**OfferFillerFieldMappingInfo**](OfferFillerFieldMappingInfo.md) |  | [optional] 
**target_object** | [**OfferTargetObject**](OfferTargetObject.md) | Empty &#x3D;&#x3D; OfferTargetObject_OFFER | [optional] 
**to** | [**Partner**](Partner.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.offer_filler_config_info import OfferFillerConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OfferFillerConfigInfo from a JSON string
offer_filler_config_info_instance = OfferFillerConfigInfo.from_json(json)
# print the JSON string representation of the object
print(OfferFillerConfigInfo.to_json())

# convert the object into a dict
offer_filler_config_info_dict = offer_filler_config_info_instance.to_dict()
# create an instance of OfferFillerConfigInfo from a dict
offer_filler_config_info_from_dict = OfferFillerConfigInfo.from_dict(offer_filler_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


