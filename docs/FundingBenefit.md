# FundingBenefit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allocated_amount** | **str** | AllocatedAmount is the total AWS set aside. Nil when the kind does not carry it. | [optional] 
**allocation_id** | **str** | AllocationID is the AWS benefit allocation id (&#x60;ben-alloc-...&#x60;). | [optional] 
**arn** | **str** | Arn is the allocation&#39;s ARN, the form a funding application&#39;s AssociatedResources names the wallet it draws on in. | [optional] 
**benefit_id** | **str** | BenefitID is the AWS benefit this allocation draws on (&#x60;ben-...&#x60;). | [optional] 
**catalog** | **str** | Catalog is the AWS catalog the allocation lives in — \&quot;AWS\&quot; in production, \&quot;Sandbox\&quot; in test. | [optional] 
**currency** | **str** | Currency is the currency of every amount above. | [optional] 
**disbursed_amount** | **str** | DisbursedAmount is cash already paid out. Disbursement only. | [optional] 
**expires_at** | **datetime** | ExpiresAt is when it stops being drawable. An expired allocation still appears here, with its remaining amount, because \&quot;why can we not use this\&quot; is a question worth answering. | [optional] 
**fulfillment_type** | **str** | FulfillmentType says which amounts below are populated: &#x60;consumable&#x60; carries all three, &#x60;credit&#x60; carries allocated and issued, and &#x60;disbursement&#x60; carries disbursed. Access-type allocations — non-monetary benefits with no balance — are not returned, as in the console wallet. The wallet shows only the consumable kind, because its donut needs all three; this API returns each wallet whatever its monetary kind and names which it is. Per-application drawdowns — cash claims and credit issued against a funding application — draw on a wallet already listed and are not returned. | [optional] 
**funding_application_id** | **str** | FundingApplicationID is the Suger row this allocation was read from. | [optional] 
**issued_amount** | **str** | IssuedAmount is the value of credit codes issued. Credit only. | [optional] 
**name** | **str** | Name is AWS&#39;s own name for the allocation. | [optional] 
**program** | **str** | Program is the funding program this benefit belongs to — MDF, POC, MAP, ISVWMP, \&quot;MPOPP:Grow\&quot;, \&quot;MPOPP:Activate\&quot;, \&quot;PIF:SCA GenAI POC\&quot; or \&quot;PIF:SCA GenAI MDF\&quot;. Empty when the benefit id is not one Suger recognises for the allocation&#39;s catalog, which is why BenefitID is returned alongside it rather than replaced by it. | [optional] 
**remaining_amount** | **str** | RemainingAmount is what is left to draw — the figure \&quot;how much funding do we have left\&quot; asks for. Consumable only. | [optional] 
**starts_at** | **datetime** | StartsAt is when the allocation becomes drawable. | [optional] 
**status** | **str** | Status is the allocation&#39;s AWS status; only an active one can be drawn against. | [optional] 
**status_reason** | **str** | StatusReason explains a non-active status when AWS gave one. | [optional] 
**utilized_amount** | **str** | UtilizedAmount is how much has been drawn. Consumable only. | [optional] 

## Example

```python
from suger_sdk_python.models.funding_benefit import FundingBenefit

# TODO update the JSON string below
json = "{}"
# create an instance of FundingBenefit from a JSON string
funding_benefit_instance = FundingBenefit.from_json(json)
# print the JSON string representation of the object
print(FundingBenefit.to_json())

# convert the object into a dict
funding_benefit_dict = funding_benefit_instance.to_dict()
# create an instance of FundingBenefit from a dict
funding_benefit_from_dict = FundingBenefit.from_dict(funding_benefit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


