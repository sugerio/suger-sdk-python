# suger_sdk_python.ProductApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_or_update_draft_product**](ProductApi.md#create_or_update_draft_product) | **POST** /org/{orgId}/draftProduct | create or update draft product
[**create_product**](ProductApi.md#create_product) | **POST** /org/{orgId}/product | create product
[**delete_product**](ProductApi.md#delete_product) | **DELETE** /org/{orgId}/product/{productId} | delete product
[**get_product**](ProductApi.md#get_product) | **GET** /org/{orgId}/product/{productId} | get product
[**list_product_metering_dimensions**](ProductApi.md#list_product_metering_dimensions) | **GET** /org/{orgId}/product/{productId}/dimension | list metering dimensions of product
[**list_products**](ProductApi.md#list_products) | **GET** /org/{orgId}/product | list products
[**list_products_by_partner**](ProductApi.md#list_products_by_partner) | **GET** /org/{orgId}/partner/{partner}/product | list products by partner
[**publish_product**](ProductApi.md#publish_product) | **PATCH** /org/{orgId}/product/{productId}/publish | publish product
[**query_products**](ProductApi.md#query_products) | **GET** /org/{orgId}/product/query | query products
[**update_product**](ProductApi.md#update_product) | **PATCH** /org/{orgId}/product/{productId} | update product
[**update_product_fulfillment_url**](ProductApi.md#update_product_fulfillment_url) | **PATCH** /org/{orgId}/product/{productId}/fulfillmentUrl | update product fulfillment url
[**update_product_meta_info**](ProductApi.md#update_product_meta_info) | **PATCH** /org/{orgId}/product/{productId}/metaInfo | update product meta info
[**update_product_price**](ProductApi.md#update_product_price) | **PATCH** /org/{orgId}/product/{productId}/price | Update product pricing (unified format)
[**update_product_pricing**](ProductApi.md#update_product_pricing) | **PATCH** /org/{orgId}/product/{productId}/pricing | update product pricing
[**update_product_targeting**](ProductApi.md#update_product_targeting) | **PATCH** /org/{orgId}/product/{productId}/targeting | update product allowlist


# **create_or_update_draft_product**
> WorkloadProduct create_or_update_draft_product(org_id, data)

create or update draft product

Create a new draft product or update the existing draft product. When updating draft product, the product.ID is required. For Azure products, put all product data in info.azureProductResource. Do not send info.azureProduct (legacy format); a payload with only info.azureProduct is rejected with 400.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.WorkloadProduct() # WorkloadProduct | the draft product to create

    try:
        # create or update draft product
        api_response = api_instance.create_or_update_draft_product(org_id, data)
        print("The response of ProductApi->create_or_update_draft_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->create_or_update_draft_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**WorkloadProduct**](WorkloadProduct.md)| the draft product to create | 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_product**
> WorkloadProduct create_product(org_id, data)

create product

create a new product in the marketplace. For Azure products, put all product data in info.azureProductResource. Do not send info.azureProduct (legacy format); a payload with only info.azureProduct is rejected with 400.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.WorkloadProduct() # WorkloadProduct | the product to create

    try:
        # create product
        api_response = api_instance.create_product(org_id, data)
        print("The response of ProductApi->create_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->create_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**WorkloadProduct**](WorkloadProduct.md)| the product to create | 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_product**
> str delete_product(org_id, product_id)

delete product

The product is soft deleted (marked as DELETED status) in Suger service. only the products with non PUBLIC status are allowed to be deleted.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID

    try:
        # delete product
        api_response = api_instance.delete_product(org_id, product_id)
        print("The response of ProductApi->delete_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->delete_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 

### Return type

**str**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Empty string if deletion is successful |  -  |
**400** | Bad request error |  -  |
**404** | Not found error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_product**
> WorkloadProduct get_product(org_id, product_id, view=view)

get product

get product by product id

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    view = 'view_example' # str | Response format: 'lite' or 'full' (default: full). 'lite' drops Info.Dimensions, which can be several MB for an aggregator-shaped product (e.g. a bundle with thousands of GCP metering dimensions). It also skips the optional AWS publish lookup. Full Limited AWS SaaS responses enrich info.pendingSubmission using a 1-minute cache and a 30-second lookup deadline; lookup failures omit this optional metadata. (optional)

    try:
        # get product
        api_response = api_instance.get_product(org_id, product_id, view=view)
        print("The response of ProductApi->get_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->get_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **view** | **str**| Response format: &#39;lite&#39; or &#39;full&#39; (default: full). &#39;lite&#39; drops Info.Dimensions, which can be several MB for an aggregator-shaped product (e.g. a bundle with thousands of GCP metering dimensions). It also skips the optional AWS publish lookup. Full Limited AWS SaaS responses enrich info.pendingSubmission using a 1-minute cache and a 30-second lookup deadline; lookup failures omit this optional metadata. | [optional] 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**404** | Not found error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_product_metering_dimensions**
> List[MeteringDimension] list_product_metering_dimensions(org_id, product_id)

list metering dimensions of product

list all metering dimensions of the given product

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.metering_dimension import MeteringDimension
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID

    try:
        # list metering dimensions of product
        api_response = api_instance.list_product_metering_dimensions(org_id, product_id)
        print("The response of ProductApi->list_product_metering_dimensions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->list_product_metering_dimensions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 

### Return type

[**List[MeteringDimension]**](MeteringDimension.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**404** | Not found error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_products**
> List[WorkloadProduct] list_products(org_id, partner=partner, limit=limit, offset=offset, view=view, for_create_offer=for_create_offer, salesforce_opportunity_id=salesforce_opportunity_id, salesforce_quote_id=salesforce_quote_id, hubspot_deal_id=hubspot_deal_id, dynamics365_opportunity_id=dynamics365_opportunity_id, list_product_filter_script=list_product_filter_script)

list products

List products under the given organization. NOTE: limit defaults to 100 (max 1000) — always pass one, and a single call returns at most one page, never the whole catalogue. Use QueryProducts when you need to select fields, sort, or filter: this endpoint returns whole records in no particular order.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    partner = 'partner_example' # str | Filter by partner (optional)
    limit = 56 # int | List pagination size, default 100, max value is 1000 (optional)
    offset = 56 # int | List pagination offset, default 0 (optional)
    view = 'view_example' # str | Response format: 'lite' or 'full' (default: full). 'lite' excludes info/metaInfo fields. (optional)
    for_create_offer = True # bool | Enable product filtering for create offer purpose (optional)
    salesforce_opportunity_id = 'salesforce_opportunity_id_example' # str | Salesforce Opportunity ID for product filtering (used with forCreateOffer=true) (optional)
    salesforce_quote_id = 'salesforce_quote_id_example' # str | Salesforce Quote ID for product filtering (used with forCreateOffer=true) (optional)
    hubspot_deal_id = 'hubspot_deal_id_example' # str | HubSpot Deal ID for product filtering (used with forCreateOffer=true) (optional)
    dynamics365_opportunity_id = 'dynamics365_opportunity_id_example' # str | Microsoft Dynamics 365 Opportunity GUID for product filtering (used with forCreateOffer=true) (optional)
    list_product_filter_script = 'list_product_filter_script_example' # str | Admin only, with forCreateOffer=true: preview this unsaved List Products Filter script; the saved one is not used for this request. Preview does not fall back: a script that matches nothing returns [] and a script that throws or sets a non-string-array productIds returns 400 with the JavaScript error. The URL-encoded script must fit the 16 KB request-line-plus-headers limit. (optional)

    try:
        # list products
        api_response = api_instance.list_products(org_id, partner=partner, limit=limit, offset=offset, view=view, for_create_offer=for_create_offer, salesforce_opportunity_id=salesforce_opportunity_id, salesforce_quote_id=salesforce_quote_id, hubspot_deal_id=hubspot_deal_id, dynamics365_opportunity_id=dynamics365_opportunity_id, list_product_filter_script=list_product_filter_script)
        print("The response of ProductApi->list_products:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->list_products: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **partner** | **str**| Filter by partner | [optional] 
 **limit** | **int**| List pagination size, default 100, max value is 1000 | [optional] 
 **offset** | **int**| List pagination offset, default 0 | [optional] 
 **view** | **str**| Response format: &#39;lite&#39; or &#39;full&#39; (default: full). &#39;lite&#39; excludes info/metaInfo fields. | [optional] 
 **for_create_offer** | **bool**| Enable product filtering for create offer purpose | [optional] 
 **salesforce_opportunity_id** | **str**| Salesforce Opportunity ID for product filtering (used with forCreateOffer&#x3D;true) | [optional] 
 **salesforce_quote_id** | **str**| Salesforce Quote ID for product filtering (used with forCreateOffer&#x3D;true) | [optional] 
 **hubspot_deal_id** | **str**| HubSpot Deal ID for product filtering (used with forCreateOffer&#x3D;true) | [optional] 
 **dynamics365_opportunity_id** | **str**| Microsoft Dynamics 365 Opportunity GUID for product filtering (used with forCreateOffer&#x3D;true) | [optional] 
 **list_product_filter_script** | **str**| Admin only, with forCreateOffer&#x3D;true: preview this unsaved List Products Filter script; the saved one is not used for this request. Preview does not fall back: a script that matches nothing returns [] and a script that throws or sets a non-string-array productIds returns 400 with the JavaScript error. The URL-encoded script must fit the 16 KB request-line-plus-headers limit. | [optional] 

### Return type

[**List[WorkloadProduct]**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error, or the JavaScript error of a listProductFilterScript preview |  -  |
**401** | listProductFilterScript requires the org ADMIN role |  -  |
**429** | Too many concurrent listProductFilterScript previews |  -  |
**500** | Internal server error |  -  |
**503** | The script engine is saturated; retry the listProductFilterScript preview |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_products_by_partner**
> List[WorkloadProduct] list_products_by_partner(org_id, partner)

list products by partner

List all products under the given organization and cloud partner. Returns every matching product with every field and takes NO pagination. Use QueryProducts with q=(= partner "AZURE") and page_size — the partner filter is the only thing this endpoint adds, and q expresses it with a limit.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    partner = 'partner_example' # str | Cloud Partner

    try:
        # list products by partner
        api_response = api_instance.list_products_by_partner(org_id, partner)
        print("The response of ProductApi->list_products_by_partner:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->list_products_by_partner: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **partner** | **str**| Cloud Partner | 

### Return type

[**List[WorkloadProduct]**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **publish_product**
> WorkloadProduct publish_product(org_id, product_id, data)

publish product

publish the given product to the public status in the marketplace

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.WorkloadProduct() # WorkloadProduct | the product to publish

    try:
        # publish product
        api_response = api_instance.publish_product(org_id, product_id, data)
        print("The response of ProductApi->publish_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->publish_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**WorkloadProduct**](WorkloadProduct.md)| the product to publish | 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**404** | Not found error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **query_products**
> CrudListBaseResponseOrmProduct query_products(org_id, page_size=page_size, page_number=page_number, fields=fields, q=q, s=s, for_create_offer=for_create_offer, salesforce_opportunity_id=salesforce_opportunity_id, salesforce_quote_id=salesforce_quote_id, hubspot_deal_id=hubspot_deal_id, dynamics365_opportunity_id=dynamics365_opportunity_id)

query products

Query products with filtering, sorting, and pagination using CRUD query language. Supports complex filters, sorting by multiple fields, and pagination.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_product import CrudListBaseResponseOrmProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    page_size = 56 # int | Number of items per page (default 100, max 200) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    fields = 'fields_example' # str | Comma-separated fields to return (e.g., 'id,name,status'). Dot notation supported. Ignored when forCreateOffer=true. (optional)
    q = 'q_example' # str | LISP-style filter expression (e.g., '(= partner \\ (optional)
    s = 's_example' # str | Sort fields: 'field:asc,field2:desc' or '-field,field2' format (optional)
    for_create_offer = True # bool | When true, runs the per-org JS filter (FilterProductsForCreateOffer) on the page. fields= is ignored at the DB-SELECT level so the JS sandbox sees complete records. (optional)
    salesforce_opportunity_id = 'salesforce_opportunity_id_example' # str | Forwarded to the JS sandbox as $salesforceOpportunityId. Only used when forCreateOffer=true. (optional)
    salesforce_quote_id = 'salesforce_quote_id_example' # str | Forwarded to the JS sandbox as $salesforceQuoteId. Only used when forCreateOffer=true. (optional)
    hubspot_deal_id = 'hubspot_deal_id_example' # str | Forwarded to the JS sandbox as $hubspotDealId. Only used when forCreateOffer=true. (optional)
    dynamics365_opportunity_id = 'dynamics365_opportunity_id_example' # str | Forwarded to the JS sandbox as $dynamics365OpportunityId (Dataverse opportunity GUID). Only used when forCreateOffer=true. (optional)

    try:
        # query products
        api_response = api_instance.query_products(org_id, page_size=page_size, page_number=page_number, fields=fields, q=q, s=s, for_create_offer=for_create_offer, salesforce_opportunity_id=salesforce_opportunity_id, salesforce_quote_id=salesforce_quote_id, hubspot_deal_id=hubspot_deal_id, dynamics365_opportunity_id=dynamics365_opportunity_id)
        print("The response of ProductApi->query_products:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->query_products: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **page_size** | **int**| Number of items per page (default 100, max 200) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **fields** | **str**| Comma-separated fields to return (e.g., &#39;id,name,status&#39;). Dot notation supported. Ignored when forCreateOffer&#x3D;true. | [optional] 
 **q** | **str**| LISP-style filter expression (e.g., &#39;(&#x3D; partner \\ | [optional] 
 **s** | **str**| Sort fields: &#39;field:asc,field2:desc&#39; or &#39;-field,field2&#39; format | [optional] 
 **for_create_offer** | **bool**| When true, runs the per-org JS filter (FilterProductsForCreateOffer) on the page. fields&#x3D; is ignored at the DB-SELECT level so the JS sandbox sees complete records. | [optional] 
 **salesforce_opportunity_id** | **str**| Forwarded to the JS sandbox as $salesforceOpportunityId. Only used when forCreateOffer&#x3D;true. | [optional] 
 **salesforce_quote_id** | **str**| Forwarded to the JS sandbox as $salesforceQuoteId. Only used when forCreateOffer&#x3D;true. | [optional] 
 **hubspot_deal_id** | **str**| Forwarded to the JS sandbox as $hubspotDealId. Only used when forCreateOffer&#x3D;true. | [optional] 
 **dynamics365_opportunity_id** | **str**| Forwarded to the JS sandbox as $dynamics365OpportunityId (Dataverse opportunity GUID). Only used when forCreateOffer&#x3D;true. | [optional] 

### Return type

[**CrudListBaseResponseOrmProduct**](CrudListBaseResponseOrmProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_product**
> WorkloadProduct update_product(org_id, product_id, data)

update product

update product info, no price update is allowed via this API.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.WorkloadProduct() # WorkloadProduct | the product to update

    try:
        # update product
        api_response = api_instance.update_product(org_id, product_id, data)
        print("The response of ProductApi->update_product:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->update_product: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**WorkloadProduct**](WorkloadProduct.md)| the product to update | 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_product_fulfillment_url**
> WorkloadProduct update_product_fulfillment_url(org_id, product_id, data)

update product fulfillment url

update the fulfillment url of the given product

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.update_product_params import UpdateProductParams
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.UpdateProductParams() # UpdateProductParams | Update Product Params

    try:
        # update product fulfillment url
        api_response = api_instance.update_product_fulfillment_url(org_id, product_id, data)
        print("The response of ProductApi->update_product_fulfillment_url:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->update_product_fulfillment_url: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**UpdateProductParams**](UpdateProductParams.md)| Update Product Params | 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_product_meta_info**
> WorkloadMetaInfo update_product_meta_info(org_id, product_id, data)

update product meta info

Update the meta info of the given product.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_meta_info import WorkloadMetaInfo
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.WorkloadMetaInfo() # WorkloadMetaInfo | Product meta info to update

    try:
        # update product meta info
        api_response = api_instance.update_product_meta_info(org_id, product_id, data)
        print("The response of ProductApi->update_product_meta_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->update_product_meta_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**WorkloadMetaInfo**](WorkloadMetaInfo.md)| Product meta info to update | 

### Return type

[**WorkloadMetaInfo**](WorkloadMetaInfo.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_product_price**
> UpdateProductPriceResponse update_product_price(org_id, product_id, data)

Update product pricing (unified format)

Update AWS or Azure product pricing with one partner-agnostic request (plans[] with commits + dimensions). Azure auto-goes-live. Set skipProductUpdate (without plans) to leave the list price unchanged and instead re-apply each AWS private offer's stored discount to the current list price of the product's usage dimensions; offers priced with committed or upfront terms are not re-priced.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.update_product_price_request import UpdateProductPriceRequest
from suger_sdk_python.models.update_product_price_response import UpdateProductPriceResponse
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.UpdateProductPriceRequest() # UpdateProductPriceRequest | the unified pricing changes

    try:
        # Update product pricing (unified format)
        api_response = api_instance.update_product_price(org_id, product_id, data)
        print("The response of ProductApi->update_product_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->update_product_price: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**UpdateProductPriceRequest**](UpdateProductPriceRequest.md)| the unified pricing changes | 

### Return type

[**UpdateProductPriceResponse**](UpdateProductPriceResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**409** | Conflict: a change to this product is still being processed by the marketplace |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_product_pricing**
> WorkloadProduct update_product_pricing(org_id, product_id, data)

update product pricing

update product pricing/terms info.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_product import WorkloadProduct
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.WorkloadProduct() # WorkloadProduct | the product with updated pricing

    try:
        # update product pricing
        api_response = api_instance.update_product_pricing(org_id, product_id, data)
        print("The response of ProductApi->update_product_pricing:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->update_product_pricing: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**WorkloadProduct**](WorkloadProduct.md)| the product with updated pricing | 

### Return type

[**WorkloadProduct**](WorkloadProduct.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_product_targeting**
> OperationExecutionDetails update_product_targeting(org_id, product_id, data)

update product allowlist

Replace the buyer AWS accounts allowlisted to view and subscribe to a Limited-visibility AWS SaaS listing. buyerAwsAccountIds is required and is the complete allowlist: accounts not in it are removed, and an explicit empty array clears every account the seller added. Supported for AWS SaaS listings only, and only while the listing is still Limited. AWS keeps no allowlist for professional services listings, and AMI, container and machine-learning listings are not supported yet. The change is applied asynchronously; the product is marked PENDING_UPDATE and the workflow writes the terminal status.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.operation_execution_details import OperationExecutionDetails
from suger_sdk_python.models.update_product_targeting_request import UpdateProductTargetingRequest
from suger_sdk_python.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.suger.cloud
# See configuration.py for a list of all supported configuration parameters.
configuration = suger_sdk_python.Configuration(
    host = "https://api.suger.cloud"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with suger_sdk_python.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = suger_sdk_python.ProductApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    product_id = 'product_id_example' # str | Product ID
    data = suger_sdk_python.UpdateProductTargetingRequest() # UpdateProductTargetingRequest | the complete buyer allowlist

    try:
        # update product allowlist
        api_response = api_instance.update_product_targeting(org_id, product_id, data)
        print("The response of ProductApi->update_product_targeting:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProductApi->update_product_targeting: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **product_id** | **str**| Product ID | 
 **data** | [**UpdateProductTargetingRequest**](UpdateProductTargetingRequest.md)| the complete buyer allowlist | 

### Return type

[**OperationExecutionDetails**](OperationExecutionDetails.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad request error |  -  |
**409** | An update to this product is already in progress |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

