# StructsBatchPreviewCosellReferralsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**crm_partner** | [**Partner**](Partner.md) |  | 
**crm_record_ids** | **List[str]** |  | 
**partner** | [**Partner**](Partner.md) |  | 

## Example

```python
from suger_sdk_python.models.structs_batch_preview_cosell_referrals_request import StructsBatchPreviewCosellReferralsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StructsBatchPreviewCosellReferralsRequest from a JSON string
structs_batch_preview_cosell_referrals_request_instance = StructsBatchPreviewCosellReferralsRequest.from_json(json)
# print the JSON string representation of the object
print(StructsBatchPreviewCosellReferralsRequest.to_json())

# convert the object into a dict
structs_batch_preview_cosell_referrals_request_dict = structs_batch_preview_cosell_referrals_request_instance.to_dict()
# create an instance of StructsBatchPreviewCosellReferralsRequest from a dict
structs_batch_preview_cosell_referrals_request_from_dict = StructsBatchPreviewCosellReferralsRequest.from_dict(structs_batch_preview_cosell_referrals_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


