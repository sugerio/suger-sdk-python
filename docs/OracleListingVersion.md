# OracleListingVersion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Description is the version description. | [optional] 
**number** | **str** | Number is the version number, e.g. 1.0. | [optional] 
**release_date** | **str** | ReleaseDate is the release date as Oracle stores it. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_listing_version import OracleListingVersion

# TODO update the JSON string below
json = "{}"
# create an instance of OracleListingVersion from a JSON string
oracle_listing_version_instance = OracleListingVersion.from_json(json)
# print the JSON string representation of the object
print(OracleListingVersion.to_json())

# convert the object into a dict
oracle_listing_version_dict = oracle_listing_version_instance.to_dict()
# create an instance of OracleListingVersion from a dict
oracle_listing_version_from_dict = OracleListingVersion.from_dict(oracle_listing_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


