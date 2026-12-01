# AwsMarketplaceAgreementV2


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**acceptance_time** | **datetime** |  | [optional] 
**agreement_id** | **str** | AWS Marketplace Agreement Id | [optional] 
**agreement_type** | **str** |  | [optional] 
**buyer_account_id** | **str** | The AWS Account Id of the buyer in AWS Marketplace | [optional] 
**end_time** | **datetime** |  | [optional] 
**end_time_behavior** | [**AwsEndTimeBehavior**](AwsEndTimeBehavior.md) | Renewal end-of-term behavior for pre-authorized auto-renewal (PAR), read from DescribeAgreement. Present only while ACTIVE with an end time; nil for terminal/perpetual. | [optional] 
**free_trial_end_time** | **datetime** | When the agreement&#39;s free trial ends, from the AWS Agreement API (SearchAgreements FreeTrialEndTime / DescribeAgreement FreeTrialSummary.TrialEndTime). nil when the agreement has no trial, or when it was built from an EventBridge event. For a legacy trial it equals EndTime. | [optional] 
**initial_agreement_id** | **str** | Root of the agreement provenance chain (DescribeAgreement.InitialAgreementId). Present on every agreement incl. terminal ones; equals the agreement&#39;s own id for standalone agreements, or the chain root for renewals. The single stored renewal-chain grouping key — predecessor and cycle \&quot;N of M\&quot; are DERIVED at read time from this + StartTime ordering (data-model Entity 3). | [optional] 
**license_arn** | **str** | AWS License Manager license ARN associated with this agreement (Concurrent Agreement support). | [optional] 
**offer_id** | **str** | AWS Marketplace Offer Id | [optional] 
**offer_set_id** | **str** | AWS Marketplace OfferSet Id, available for agreements originated from an offer associated with an offerSet. | [optional] 
**product_id** | **str** | AWS Marketplace Product Id | [optional] 
**product_type** | **str** |  | [optional] 
**seller_account_id** | **str** | The AWS Account Id of the seller in AWS Marketplace | [optional] 
**start_time** | **datetime** |  | [optional] 
**status** | [**AwsMarketplaceAgreementStatus**](AwsMarketplaceAgreementStatus.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_marketplace_agreement_v2 import AwsMarketplaceAgreementV2

# TODO update the JSON string below
json = "{}"
# create an instance of AwsMarketplaceAgreementV2 from a JSON string
aws_marketplace_agreement_v2_instance = AwsMarketplaceAgreementV2.from_json(json)
# print the JSON string representation of the object
print(AwsMarketplaceAgreementV2.to_json())

# convert the object into a dict
aws_marketplace_agreement_v2_dict = aws_marketplace_agreement_v2_instance.to_dict()
# create an instance of AwsMarketplaceAgreementV2 from a dict
aws_marketplace_agreement_v2_from_dict = AwsMarketplaceAgreementV2.from_dict(aws_marketplace_agreement_v2_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


