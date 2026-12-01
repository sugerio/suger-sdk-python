# LicenseView


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**end_date** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**license_type** | **str** |  | [optional] 
**start_date** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.license_view import LicenseView

# TODO update the JSON string below
json = "{}"
# create an instance of LicenseView from a JSON string
license_view_instance = LicenseView.from_json(json)
# print the JSON string representation of the object
print(LicenseView.to_json())

# convert the object into a dict
license_view_dict = license_view_instance.to_dict()
# create an instance of LicenseView from a dict
license_view_from_dict = LicenseView.from_dict(license_view_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


