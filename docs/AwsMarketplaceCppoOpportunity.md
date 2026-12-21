# AwsMarketplaceCppoOpportunity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_date** | **datetime** |  | [optional] 
**description** | **str** |  | [optional] 
**dimensions** | [**List[AwsProductDimension]**](AwsProductDimension.md) |  | [optional] 
**manufacturer_account_id** | **str** |  | [optional] 
**manufacturer_legal_name** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**offer_details** | [**AwsMarketplaceCppoOpportunityOfferDetails**](AwsMarketplaceCppoOpportunityOfferDetails.md) |  | [optional] 
**pre_existing_buyer_agreement** | [**AwsMarketplacePreExistingAgreement**](AwsMarketplacePreExistingAgreement.md) |  | [optional] 
**product_id** | **str** |  | [optional] 
**product_name** | **str** |  | [optional] 
**rules** | [**List[AwsMarketplaceCppoOpportunityRule]**](AwsMarketplaceCppoOpportunityRule.md) |  | [optional] 
**status** | **str** |  | [optional] 
**terms** | [**List[AwsMarketplaceCppoOpportunityTerm]**](AwsMarketplaceCppoOpportunityTerm.md) |  | [optional] 
**discount_type** | [**AwsMarketplaceCppoDiscountType**](AwsMarketplaceCppoDiscountType.md) | The following fields are not from the AWS Catalog API and are used only when creating a CPPO_OUT offer. They are absent when the opportunity is fetched from the AWS Catalog API. | [optional] 
**maximum_agreement_start_date** | **datetime** | Use this field to modify and control the product agreement duration. | [optional] 
**opportunity_duration_type** | [**AwsMarketplaceCppoDurationType**](AwsMarketplaceCppoDurationType.md) |  | [optional] 
**opportunity_id** | **str** |  | [optional] 
**partner_id** | **str** |  | [optional] 
**purchase_constraints** | [**AwsMarketplacePurchaseConstraints**](AwsMarketplacePurchaseConstraints.md) |  | [optional] 
**reseller_role** | **str** | The role of the reseller that receives the authorization: ChannelPartner or Distributor. Defaults to ChannelPartner when omitted. ChannelPartner: the channel partner uses the authorization to create CPPOs for buyers. Distributor: for AWS Brazil 2P only. partnerId must be AWS Brazil (664418980131), which creates the offer for the buyer. AWS Brazil accepts no other role. Creating this authorization automatically applies the AWS Brazil 2P Distribution Program Seller Terms. The seller can create it through the API without accepting the terms in Partner Central first. Brazil 2P does not use tax inheritance. AWS pays the AWS account whose credentials are used to create the authorization. A parent account&#39;s tax settings do not apply. A Distributor authorization requires a SaaS product, opportunityDurationType ONE_TIME, one buyerAwsAccountIds entry, currency USD, eulaType CUSTOM, and the BR entry of metaInfo.awsCppoAcknowledgments with both acknowledgments true. Unsupported fields, such as info.awsNetPaymentTerm, are removed on create. | [optional] 

## Example

```python
from suger_sdk_python.models.aws_marketplace_cppo_opportunity import AwsMarketplaceCppoOpportunity

# TODO update the JSON string below
json = "{}"
# create an instance of AwsMarketplaceCppoOpportunity from a JSON string
aws_marketplace_cppo_opportunity_instance = AwsMarketplaceCppoOpportunity.from_json(json)
# print the JSON string representation of the object
print(AwsMarketplaceCppoOpportunity.to_json())

# convert the object into a dict
aws_marketplace_cppo_opportunity_dict = aws_marketplace_cppo_opportunity_instance.to_dict()
# create an instance of AwsMarketplaceCppoOpportunity from a dict
aws_marketplace_cppo_opportunity_from_dict = AwsMarketplaceCppoOpportunity.from_dict(aws_marketplace_cppo_opportunity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


