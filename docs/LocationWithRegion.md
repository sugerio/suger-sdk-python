# LocationWithRegion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**location** | **str** | Location is the customer location string (e.g., \&quot;Seattle, WA, US\&quot;, \&quot;London, UK\&quot;). | [optional] 
**region** | **str** | Region is the mapped sales territory (e.g., \&quot;US West\&quot;, \&quot;EMEA\&quot;, \&quot;APAC\&quot;). | [optional] 

## Example

```python
from suger_sdk_python.models.location_with_region import LocationWithRegion

# TODO update the JSON string below
json = "{}"
# create an instance of LocationWithRegion from a JSON string
location_with_region_instance = LocationWithRegion.from_json(json)
# print the JSON string representation of the object
print(LocationWithRegion.to_json())

# convert the object into a dict
location_with_region_dict = location_with_region_instance.to_dict()
# create an instance of LocationWithRegion from a dict
location_with_region_from_dict = LocationWithRegion.from_dict(location_with_region_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


