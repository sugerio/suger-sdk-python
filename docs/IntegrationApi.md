# suger_sdk_python.IntegrationApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_enrichment_progress**](IntegrationApi.md#get_enrichment_progress) | **GET** /org/{orgId}/integration/{partner}/{service}/enrichment/progress | Get CRM enrichment progress
[**validate_enrichment_query**](IntegrationApi.md#validate_enrichment_query) | **POST** /org/{orgId}/integration/{partner}/{service}/enrichment/validate-query | Validate CRM enrichment query


# **get_enrichment_progress**
> HandlerGetEnrichmentProgressResponse get_enrichment_progress(org_id, partner, service, record_type)

Get CRM enrichment progress

Returns progress details (processed / total / failed counts) for a CRM enrichment run scoped to the given record type.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.handler_get_enrichment_progress_response import HandlerGetEnrichmentProgressResponse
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
    api_instance = suger_sdk_python.IntegrationApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    partner = 'partner_example' # str | Partner (SALESFORCE or HUBSPOT)
    service = 'service_example' # str | Service (CRM)
    record_type = 'record_type_example' # str | CRM record type (e.g. Opportunity, Account)

    try:
        # Get CRM enrichment progress
        api_response = api_instance.get_enrichment_progress(org_id, partner, service, record_type)
        print("The response of IntegrationApi->get_enrichment_progress:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntegrationApi->get_enrichment_progress: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **partner** | **str**| Partner (SALESFORCE or HUBSPOT) | 
 **service** | **str**| Service (CRM) | 
 **record_type** | **str**| CRM record type (e.g. Opportunity, Account) | 

### Return type

[**HandlerGetEnrichmentProgressResponse**](HandlerGetEnrichmentProgressResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request |  -  |
**404** | Integration not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **validate_enrichment_query**
> HandlerValidateQueryResponse validate_enrichment_query(org_id, partner, service, request)

Validate CRM enrichment query

Validates a SOQL (Salesforce) or Search API (HubSpot) query by executing it and returning the matched record count.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.handler_validate_query_request import HandlerValidateQueryRequest
from suger_sdk_python.models.handler_validate_query_response import HandlerValidateQueryResponse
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
    api_instance = suger_sdk_python.IntegrationApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    partner = 'partner_example' # str | Partner (SALESFORCE or HUBSPOT)
    service = 'service_example' # str | Service (CRM)
    request = suger_sdk_python.HandlerValidateQueryRequest() # HandlerValidateQueryRequest | Query validation request

    try:
        # Validate CRM enrichment query
        api_response = api_instance.validate_enrichment_query(org_id, partner, service, request)
        print("The response of IntegrationApi->validate_enrichment_query:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntegrationApi->validate_enrichment_query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **partner** | **str**| Partner (SALESFORCE or HUBSPOT) | 
 **service** | **str**| Service (CRM) | 
 **request** | [**HandlerValidateQueryRequest**](HandlerValidateQueryRequest.md)| Query validation request | 

### Return type

[**HandlerValidateQueryResponse**](HandlerValidateQueryResponse.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad request |  -  |
**404** | Integration not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

