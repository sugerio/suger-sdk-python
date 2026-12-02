# CosellAgentFundRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_benefit_application** | [**TypesBenefitApplication**](TypesBenefitApplication.md) |  | 
**credit_confirmation_required** | **bool** | CreditConfirmationRequired is set by Suger, never the caller, on a deal over $1M: the credit is prefilled at 1% of the total contract value, the request never files itself in Auto, and the person approving it confirms the amount with fundRequest.creditAmount on the decision. | [optional] 
**funding_application_id** | **str** | FundingApplicationID is the funding application filed from this request; empty until filed. | [optional] 
**hubspot_deal_id** | **str** |  | [optional] 
**salesforce_opportunity_id** | **str** | SalesforceOpportunityID and HubspotDealID link the application to the CRM deal, when known. | [optional] 
**summary** | **str** | Summary is one sentence for the approval card, e.g. \&quot;$12,000 MPOPP Activate credit for the Acme private offer\&quot;. | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_agent_fund_request import CosellAgentFundRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAgentFundRequest from a JSON string
cosell_agent_fund_request_instance = CosellAgentFundRequest.from_json(json)
# print the JSON string representation of the object
print(CosellAgentFundRequest.to_json())

# convert the object into a dict
cosell_agent_fund_request_dict = cosell_agent_fund_request_instance.to_dict()
# create an instance of CosellAgentFundRequest from a dict
cosell_agent_fund_request_from_dict = CosellAgentFundRequest.from_dict(cosell_agent_fund_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


