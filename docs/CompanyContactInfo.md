# CompanyContactInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**apollo_id** | **str** | ApolloID is the Apollo.io person ID for re-enrichment. | [optional] 
**is_primary** | **bool** | IsPrimary indicates this is the highest-seniority partnership contact. | [optional] 
**seniority** | **str** | Seniority is the contact&#39;s seniority level inferred from job title (e.g., \&quot;vp\&quot;, \&quot;director\&quot;, \&quot;manager\&quot;, \&quot;ic\&quot;). | [optional] 
**state** | **str** | State is the person&#39;s state or province, as the provider spells it (e.g. \&quot;Texas\&quot;). It sits beside the City and Country columns so a city name shared by two states (Arlington TX / Arlington VA) can be told apart. | [optional] 
**work_experiences** | [**List[WorkExperience]**](WorkExperience.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.company_contact_info import CompanyContactInfo

# TODO update the JSON string below
json = "{}"
# create an instance of CompanyContactInfo from a JSON string
company_contact_info_instance = CompanyContactInfo.from_json(json)
# print the JSON string representation of the object
print(CompanyContactInfo.to_json())

# convert the object into a dict
company_contact_info_dict = company_contact_info_instance.to_dict()
# create an instance of CompanyContactInfo from a dict
company_contact_info_from_dict = CompanyContactInfo.from_dict(company_contact_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


