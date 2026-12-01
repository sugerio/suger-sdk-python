# OrmFundingApplication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approval_info** | [**ApprovalInfo**](ApprovalInfo.md) | ApprovalInfo holds the value of the \&quot;approval_info\&quot; field. | [optional] 
**creation_time** | **str** | CreationTime holds the value of the \&quot;creation_time\&quot; field. | [optional] 
**error_messages** | **List[str]** | ErrorMessages holds the value of the \&quot;error_messages\&quot; field. | [optional] 
**external_id** | **str** | ExternalID holds the value of the \&quot;external_id\&quot; field. | [optional] 
**hubspot_deal_id** | **str** | HubspotDealID holds the value of the \&quot;hubspot_deal_id\&quot; field. | [optional] 
**id** | **str** | ID of the ent. | [optional] 
**info** | [**StructsFundingApplicationInfo**](StructsFundingApplicationInfo.md) | Info holds the value of the \&quot;info\&quot; field. | [optional] 
**last_update_time** | **str** | LastUpdateTime holds the value of the \&quot;last_update_time\&quot; field. | [optional] 
**organization_id** | **str** | OrganizationID holds the value of the \&quot;organization_id\&quot; field. | [optional] 
**partner** | [**FundingapplicationPartner**](FundingapplicationPartner.md) | Partner holds the value of the \&quot;partner\&quot; field. | [optional] 
**salesforce_funding_id** | **str** | SalesforceFundingID holds the value of the \&quot;salesforce_funding_id\&quot; field. | [optional] 
**salesforce_opportunity_id** | **str** | SalesforceOpportunityID holds the value of the \&quot;salesforce_opportunity_id\&quot; field. | [optional] 
**status** | **str** | Status holds the value of the \&quot;status\&quot; field. | [optional] 

## Example

```python
from suger_sdk_python.models.orm_funding_application import OrmFundingApplication

# TODO update the JSON string below
json = "{}"
# create an instance of OrmFundingApplication from a JSON string
orm_funding_application_instance = OrmFundingApplication.from_json(json)
# print the JSON string representation of the object
print(OrmFundingApplication.to_json())

# convert the object into a dict
orm_funding_application_dict = orm_funding_application_instance.to_dict()
# create an instance of OrmFundingApplication from a dict
orm_funding_application_from_dict = OrmFundingApplication.from_dict(orm_funding_application_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


