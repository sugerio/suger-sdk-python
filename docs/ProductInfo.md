# ProductInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alibaba_product** | [**AlibabaMarketplaceProduct**](AlibabaMarketplaceProduct.md) |  | [optional] 
**attributes** | **Dict[str, str]** |  | [optional] 
**aws_ami_product** | [**AwsProduct**](AwsProduct.md) |  | [optional] 
**aws_container_product** | [**AwsProduct**](AwsProduct.md) |  | [optional] 
**aws_machine_learning_product** | [**AwsProduct**](AwsProduct.md) |  | [optional] 
**aws_professional_services_product** | [**AwsProduct**](AwsProduct.md) |  | [optional] 
**aws_purchase_constraints** | [**AwsMarketplacePurchaseConstraints**](AwsMarketplacePurchaseConstraints.md) |  | [optional] 
**aws_saas_product** | [**AwsProduct**](AwsProduct.md) |  | [optional] 
**aws_service_integrated_product** | [**AwsProduct**](AwsProduct.md) | AwsServiceIntegratedProduct holds a listing of the AWS Marketplace Product@1.0 entity (\&quot;products integrated with AWS services\&quot;: ECR Public, RTB Fabric, SSE Connect, DaaS). Only ECR Public listings get ProductType_SERVICE_INTEGRATED; the other delivery kinds are stored with ProductType_UNKNOWN. | [optional] 
**aws_sns_subscriptions** | [**List[AwsSnsSubscription]**](AwsSnsSubscription.md) |  | [optional] 
**azure_product** | [**AzureProduct**](AzureProduct.md) |  | [optional] 
**azure_product_resource** | [**AzureMarketplaceProductResource**](AzureMarketplaceProductResource.md) |  | [optional] 
**commits** | [**List[CommitDimension]**](CommitDimension.md) |  | [optional] 
**company_id** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 
**dimensions** | [**List[MeteringDimension]**](MeteringDimension.md) |  | [optional] 
**eula_type** | [**EulaType**](EulaType.md) | The public offer&#39;s EULA type. | [optional] 
**eula_url** | **str** | The public offer&#39;s EULA URL. | [optional] 
**gcp_product** | [**GcpMarketplaceProduct**](GcpMarketplaceProduct.md) |  | [optional] 
**oracle_product** | [**OracleMarketplaceProduct**](OracleMarketplaceProduct.md) |  | [optional] 
**pending_submission** | [**PendingSubmission**](PendingSubmission.md) | PendingSubmission reflects whether the product currently has an in-review or staged-but-not-live pricing/listing update. Azure sync persists this; full AWS SaaS GetProduct reads enrich it from open publish change sets without persisting it. Nil when no pending update is found or the optional lookup fails; omission does not establish publication or completion. | [optional] 
**refund_cancellation_policy** | **str** |  | [optional] 
**seller_notes** | **str** |  | [optional] 
**snowflake_product** | [**SnowflakeMarketplaceProduct**](SnowflakeMarketplaceProduct.md) |  | [optional] 
**stripe_product** | [**StripeProduct**](StripeProduct.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.product_info import ProductInfo

# TODO update the JSON string below
json = "{}"
# create an instance of ProductInfo from a JSON string
product_info_instance = ProductInfo.from_json(json)
# print the JSON string representation of the object
print(ProductInfo.to_json())

# convert the object into a dict
product_info_dict = product_info_instance.to_dict()
# create an instance of ProductInfo from a dict
product_info_from_dict = ProductInfo.from_dict(product_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


