# SharedBatchCreateCosellReferralsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cosell_referrals** | [**Dict[str, OrmCosellReferral]**](OrmCosellReferral.md) |  | 
**crm_partner** | [**Partner**](Partner.md) |  | 
**partner** | [**Partner**](Partner.md) |  | 

## Example

```python
from suger_sdk_python.models.shared_batch_create_cosell_referrals_request import SharedBatchCreateCosellReferralsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SharedBatchCreateCosellReferralsRequest from a JSON string
shared_batch_create_cosell_referrals_request_instance = SharedBatchCreateCosellReferralsRequest.from_json(json)
# print the JSON string representation of the object
print(SharedBatchCreateCosellReferralsRequest.to_json())

# convert the object into a dict
shared_batch_create_cosell_referrals_request_dict = shared_batch_create_cosell_referrals_request_instance.to_dict()
# create an instance of SharedBatchCreateCosellReferralsRequest from a dict
shared_batch_create_cosell_referrals_request_from_dict = SharedBatchCreateCosellReferralsRequest.from_dict(shared_batch_create_cosell_referrals_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


