# suger_sdk_python.OfferSetApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_offer_set**](OfferSetApi.md#create_offer_set) | **POST** /org/{orgId}/offerSet | Create offer set
[**get_offer_set**](OfferSetApi.md#get_offer_set) | **GET** /org/{orgId}/offerSet/{offerSetId} | Get offer set
[**list_offer_sets**](OfferSetApi.md#list_offer_sets) | **GET** /org/{orgId}/offerSet | List offer sets


# **create_offer_set**
> CreateOfferSetParams create_offer_set(org_id, data)

Create offer set

Create an offer set: 2 to 15 private offers created together, at most one per product. All products must have the same partner, service and partner account, and on AWS every offer must list the same buyerAwsAccountIds. info.buyerNotes is required (at most 1000 bytes), metaInfo.internalNote is at most 1000 bytes, and each offer is validated as in CreateOffer and takes the offer set's expireTime. The offer set is saved as DRAFT with its offers; for AWS, creating and releasing it in AWS Marketplace then runs in the background. Returns the offer set with the created offers.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.create_offer_set_params import CreateOfferSetParams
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
    api_instance = suger_sdk_python.OfferSetApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.CreateOfferSetParams() # CreateOfferSetParams | OfferSet to create

    try:
        # Create offer set
        api_response = api_instance.create_offer_set(org_id, data)
        print("The response of OfferSetApi->create_offer_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferSetApi->create_offer_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**CreateOfferSetParams**](CreateOfferSetParams.md)| OfferSet to create | 

### Return type

[**CreateOfferSetParams**](CreateOfferSetParams.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Invalid body, offer count or notes; an unknown or mismatched product; or an offer that fails validation |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_offer_set**
> CreateOfferSetParams get_offer_set(org_id, offer_set_id)

Get offer set

Get the offer set by the given offer set ID, with its offers. An offer that cannot be read is left out of offers.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.create_offer_set_params import CreateOfferSetParams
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
    api_instance = suger_sdk_python.OfferSetApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_set_id = 'offer_set_id_example' # str | Offer Set ID

    try:
        # Get offer set
        api_response = api_instance.get_offer_set(org_id, offer_set_id)
        print("The response of OfferSetApi->get_offer_set:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferSetApi->get_offer_set: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_set_id** | **str**| Offer Set ID | 

### Return type

[**CreateOfferSetParams**](CreateOfferSetParams.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | the OfferSet Object |  -  |
**400** | Bad request error |  -  |
**404** | No offer set with this ID in the organization |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_offer_sets**
> CrudListBaseResponseOrmWorkloadOfferSet list_offer_sets(org_id, page_size=page_size, page_number=page_number, q=q, s=s)

List offer sets

List offer sets under the given organization with filtering, sorting, and pagination using CRUD query language.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_workload_offer_set import CrudListBaseResponseOrmWorkloadOfferSet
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
    api_instance = suger_sdk_python.OfferSetApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    page_size = 56 # int | Number of items per page (default 10, max 1000) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    q = 'q_example' # str | LISP-style filter expression (e.g., (= status 'ACTIVE')); an unparsable filter returns 400, text after the first complete expression is ignored, and a filter on an unknown field returns 500 (optional)
    s = 's_example' # str | Sort fields: 'field:asc,field2:desc' or '-field,field2' format (e.g., 'creation_time:desc,name:asc' or '-creation_time,name'). Unless creation_time is one of them, creation_time descending is added as the last sort key. (optional)

    try:
        # List offer sets
        api_response = api_instance.list_offer_sets(org_id, page_size=page_size, page_number=page_number, q=q, s=s)
        print("The response of OfferSetApi->list_offer_sets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferSetApi->list_offer_sets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **page_size** | **int**| Number of items per page (default 10, max 1000) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **q** | **str**| LISP-style filter expression (e.g., (&#x3D; status &#39;ACTIVE&#39;)); an unparsable filter returns 400, text after the first complete expression is ignored, and a filter on an unknown field returns 500 | [optional] 
 **s** | **str**| Sort fields: &#39;field:asc,field2:desc&#39; or &#39;-field,field2&#39; format (e.g., &#39;creation_time:desc,name:asc&#39; or &#39;-creation_time,name&#39;). Unless creation_time is one of them, creation_time descending is added as the last sort key. | [optional] 

### Return type

[**CrudListBaseResponseOrmWorkloadOfferSet**](CrudListBaseResponseOrmWorkloadOfferSet.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of offer sets |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

