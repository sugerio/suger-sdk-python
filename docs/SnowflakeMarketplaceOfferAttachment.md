# SnowflakeMarketplaceOfferAttachment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | The org file key of the uploaded PDF (org/&lt;orgID&gt;/file/&lt;fileID&gt;/&lt;fileName&gt;). | [optional] 
**name** | **str** | The file name shown to the consumer and used in the listing stage (offers/&lt;offer_name&gt;/attachments/&lt;name&gt;). Must end with .pdf. | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_marketplace_offer_attachment import SnowflakeMarketplaceOfferAttachment

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeMarketplaceOfferAttachment from a JSON string
snowflake_marketplace_offer_attachment_instance = SnowflakeMarketplaceOfferAttachment.from_json(json)
# print the JSON string representation of the object
print(SnowflakeMarketplaceOfferAttachment.to_json())

# convert the object into a dict
snowflake_marketplace_offer_attachment_dict = snowflake_marketplace_offer_attachment_instance.to_dict()
# create an instance of SnowflakeMarketplaceOfferAttachment from a dict
snowflake_marketplace_offer_attachment_from_dict = SnowflakeMarketplaceOfferAttachment.from_dict(snowflake_marketplace_offer_attachment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


