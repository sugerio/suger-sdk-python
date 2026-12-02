# StructsFundingApplicationInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_benefit_allocation** | [**TypesBenefitAllocation**](TypesBenefitAllocation.md) |  | [optional] 
**aws_benefit_allocations** | [**List[TypesBenefitAllocation]**](TypesBenefitAllocation.md) | AWSBenefitAllocations is every allocation AWS gave the application, primary first; awsBenefitAllocation holds the primary (see MergeAWSBenefitAllocation) for readers that expect one. AWS can give one application several: a legacy MDF combo request has a cash and a credit pool, and AWS re-creates some credit allocations. Rows synced before this field existed leave it empty. | [optional] 
**aws_benefit_application** | [**TypesBenefitApplication**](TypesBenefitApplication.md) |  | [optional] 
**cosell_agent** | [**FundingApplicationCosellAgentInfo**](FundingApplicationCosellAgentInfo.md) | CosellAgent is set when the Co-sell Agent filed the application, so the console can say who filed it and who approved it. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_funding_application_info import StructsFundingApplicationInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsFundingApplicationInfo from a JSON string
structs_funding_application_info_instance = StructsFundingApplicationInfo.from_json(json)
# print the JSON string representation of the object
print(StructsFundingApplicationInfo.to_json())

# convert the object into a dict
structs_funding_application_info_dict = structs_funding_application_info_instance.to_dict()
# create an instance of StructsFundingApplicationInfo from a dict
structs_funding_application_info_from_dict = StructsFundingApplicationInfo.from_dict(structs_funding_application_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


