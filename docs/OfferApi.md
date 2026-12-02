# suger_sdk_python.OfferApi

All URIs are relative to *https://api.suger.cloud*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_offer**](OfferApi.md#cancel_offer) | **POST** /org/{orgId}/offer/{offerId}/cancel | cancel offer
[**create_offer**](OfferApi.md#create_offer) | **POST** /org/{orgId}/offer | create offer
[**create_or_update_draft_offer**](OfferApi.md#create_or_update_draft_offer) | **POST** /org/{orgId}/draftOffer | create or update draft offer
[**delete_offer**](OfferApi.md#delete_offer) | **DELETE** /org/{orgId}/offer/{offerId} | delete offer
[**extend_private_offer_expiry_date**](OfferApi.md#extend_private_offer_expiry_date) | **POST** /org/{orgId}/offer/{offerId}/extendExpiryDate | extend offer expiry date
[**get_offer**](OfferApi.md#get_offer) | **GET** /org/{orgId}/offer/{offerId} | get offer
[**get_offer_by_external_id**](OfferApi.md#get_offer_by_external_id) | **GET** /org/{orgId}/offerExternalId/{offerExternalId} | get offer by external ID
[**get_offer_eula**](OfferApi.md#get_offer_eula) | **GET** /org/{orgId}/offer/{offerId}/eula | get offer EULA
[**get_offer_pdf**](OfferApi.md#get_offer_pdf) | **GET** /org/{orgId}/offer/{offerId}/pdf | get offer PDF
[**get_offer_reseller_eula**](OfferApi.md#get_offer_reseller_eula) | **GET** /org/{orgId}/offer/{offerId}/resellerEula | get offer reseller EULA
[**list_offers**](OfferApi.md#list_offers) | **GET** /org/{orgId}/offer | list offers
[**query_offers**](OfferApi.md#query_offers) | **GET** /org/{orgId}/offer/query | query offers
[**send_offer_notifications**](OfferApi.md#send_offer_notifications) | **POST** /org/{orgId}/offer/{offerId}/notifyContacts | notify offer contacts
[**sync_offer**](OfferApi.md#sync_offer) | **POST** /org/{orgId}/offer/{offerId}/sync | Sync Offer
[**update_offer_meta_info**](OfferApi.md#update_offer_meta_info) | **PATCH** /org/{orgId}/offer/{offerId}/metaInfo | update offer meta info
[**update_offer_price**](OfferApi.md#update_offer_price) | **PATCH** /org/{orgId}/offer/{offerId}/price | Update offer pricing (unified format)


# **cancel_offer**
> WorkloadOffer cancel_offer(org_id, offer_id)

cancel offer

Only the offer with status = "PENDING_ACCEPTANCE", "PENDING_CANCEL", "ACTIVE" or "USED" is allowed to cancel.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID

    try:
        # cancel offer
        api_response = api_instance.cancel_offer(org_id, offer_id)
        print("The response of OfferApi->cancel_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->cancel_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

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
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_offer**
> WorkloadOffer create_offer(org_id, data, view=view)

create offer

Create a private offer under the given organization.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.WorkloadOffer() # WorkloadOffer | Offer to create
    view = 'view_example' # str | Response format: 'id' or 'full' (default: full). 'id' returns an object holding only the created offer's id field, for callers that read nothing else; a full response repeats the whole stored offer, which can be several MB for an offer on an aggregator-shaped product. (optional)

    try:
        # create offer
        api_response = api_instance.create_offer(org_id, data, view=view)
        print("The response of OfferApi->create_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->create_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**WorkloadOffer**](WorkloadOffer.md)| Offer to create | 
 **view** | **str**| Response format: &#39;id&#39; or &#39;full&#39; (default: full). &#39;id&#39; returns an object holding only the created offer&#39;s id field, for callers that read nothing else; a full response repeats the whole stored offer, which can be several MB for an offer on an aggregator-shaped product. | [optional] 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The saved offer. With view&#x3D;id, only the id field is populated. |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_or_update_draft_offer**
> WorkloadOffer create_or_update_draft_offer(org_id, data, contacts=contacts, view=view)

create or update draft offer

Create a new draft offer or update the existing draft offer. When updating draft offer, the offer.ID is required.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    data = suger_sdk_python.WorkloadOffer() # WorkloadOffer | the draft offer to create
    contacts = 'contacts_example' # str | How to merge offer.ContactIds with the existing offer's contacts. REPLACE (default): the submitted list is the source of truth — contacts not in the body are dropped. UNION: merge the submitted contacts with what is already on the offer. Use UNION for partial updates that should not clobber contacts the user added separately. (optional)
    view = 'view_example' # str | Response format: 'id' or 'full' (default: full). 'id' returns an object holding only the saved draft offer's id field, for callers that read nothing else; a full response repeats the whole stored offer, which can be several MB for an offer on an aggregator-shaped product. (optional)

    try:
        # create or update draft offer
        api_response = api_instance.create_or_update_draft_offer(org_id, data, contacts=contacts, view=view)
        print("The response of OfferApi->create_or_update_draft_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->create_or_update_draft_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **data** | [**WorkloadOffer**](WorkloadOffer.md)| the draft offer to create | 
 **contacts** | **str**| How to merge offer.ContactIds with the existing offer&#39;s contacts. REPLACE (default): the submitted list is the source of truth — contacts not in the body are dropped. UNION: merge the submitted contacts with what is already on the offer. Use UNION for partial updates that should not clobber contacts the user added separately. | [optional] 
 **view** | **str**| Response format: &#39;id&#39; or &#39;full&#39; (default: full). &#39;id&#39; returns an object holding only the saved draft offer&#39;s id field, for callers that read nothing else; a full response repeats the whole stored offer, which can be several MB for an offer on an aggregator-shaped product. | [optional] 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The saved draft offer. With view&#x3D;id, only the id field is populated. |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_offer**
> str delete_offer(org_id, offer_id)

delete offer

The offer is soft deleted (marked as DELETED status) in Suger service. Only the offer with status = "DRAFT", "CREATE_FAILED", "EXPIRED" or "CANCELLED" is allowed to be deleted.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID

    try:
        # delete offer
        api_response = api_instance.delete_offer(org_id, offer_id)
        print("The response of OfferApi->delete_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->delete_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 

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
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **extend_private_offer_expiry_date**
> WorkloadOffer extend_private_offer_expiry_date(org_id, offer_id, new_expiry_date)

extend offer expiry date

Only the offer with status = "PENDING_ACCEPTANCE", "EXPIRED", "ACCEPTED" or "UPDATE_FAILED" is allowed to extend expiry date.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    new_expiry_date = 'new_expiry_date_example' # str | new expiry date in YYYY-MM-DD format

    try:
        # extend offer expiry date
        api_response = api_instance.extend_private_offer_expiry_date(org_id, offer_id, new_expiry_date)
        print("The response of OfferApi->extend_private_offer_expiry_date:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->extend_private_offer_expiry_date: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
 **new_expiry_date** | **str**| new expiry date in YYYY-MM-DD format | 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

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
**404** | Not found |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_offer**
> WorkloadOffer get_offer(org_id, offer_id)

get offer

Get the offer by the given offer ID.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID

    try:
        # get offer
        api_response = api_instance.get_offer(org_id, offer_id)
        print("The response of OfferApi->get_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->get_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | the Offer Object |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_offer_by_external_id**
> WorkloadOffer get_offer_by_external_id(org_id, offer_external_id)

get offer by external ID

Get the offer by the given offer external ID.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_external_id = 'offer_external_id_example' # str | Offer External ID

    try:
        # get offer by external ID
        api_response = api_instance.get_offer_by_external_id(org_id, offer_external_id)
        print("The response of OfferApi->get_offer_by_external_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->get_offer_by_external_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_external_id** | **str**| Offer External ID | 

### Return type

[**WorkloadOffer**](WorkloadOffer.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | the Offer Object |  -  |
**400** | Bad request error |  -  |
**404** | Not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_offer_eula**
> str get_offer_eula(org_id, offer_id, format=format)

get offer EULA

Get the EULA file of the given offer ID.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    format = 'format_example' # str | response format in JSON or string (optional)

    try:
        # get offer EULA
        api_response = api_instance.get_offer_eula(org_id, offer_id, format=format)
        print("The response of OfferApi->get_offer_eula:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->get_offer_eula: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
 **format** | **str**| response format in JSON or string | [optional] 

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
**200** | AWS S3 signed URL with 30 minutes expiry time |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_offer_pdf**
> str get_offer_pdf(org_id, offer_id, format=format)

get offer PDF

Render the offer's current terms (parties, dates, pricing, payment terms, marketplace details) as a shareable PDF and return a download link. The EULA is not included. Available for every offer type and status, so a draft or pending offer can be reviewed by someone without a marketplace account. An unchanged offer's PDF is reused for up to 5 minutes.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    format = 'format_example' # str | response format in JSON or string (optional)

    try:
        # get offer PDF
        api_response = api_instance.get_offer_pdf(org_id, offer_id, format=format)
        print("The response of OfferApi->get_offer_pdf:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->get_offer_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
 **format** | **str**| response format in JSON or string | [optional] 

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
**200** | AWS S3 signed URL with 1 hour expiry time |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_offer_reseller_eula**
> str get_offer_reseller_eula(org_id, offer_id, format=format)

get offer reseller EULA

Get the Reseller EULA file of the given offer ID. Answers a JSON object {"resellerEulaUrl": "..."} when format=JSON, and a bare URL string otherwise.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    format = 'format_example' # str | response format in JSON or string (optional)

    try:
        # get offer reseller EULA
        api_response = api_instance.get_offer_reseller_eula(org_id, offer_id, format=format)
        print("The response of OfferApi->get_offer_reseller_eula:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->get_offer_reseller_eula: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
 **format** | **str**| response format in JSON or string | [optional] 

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
**200** | AWS S3 signed URL with 30 minutes expiry time |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_offers**
> List[WorkloadOffer] list_offers(org_id, status=status, partner=partner, offer_type=offer_type, product_id=product_id, buyer_id=buyer_id, hubspot_deal_id=hubspot_deal_id, salesforce_opportunity_id=salesforce_opportunity_id, dynamics365_opportunity_id=dynamics365_opportunity_id, contact_id=contact_id, channel_type=channel_type, pricing_type=pricing_type, product_type=product_type, limit=limit, offset=offset)

list offers

List offers under the given organization with pagination and optional filter. NOTE: limit defaults to 1000 — always pass one. Use QueryOffers when you need to select fields, sort, or read fewer than a page: this endpoint returns whole records in no particular order.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.workload_offer import WorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    status = 'status_example' # str | filter by offer status (optional)
    partner = 'partner_example' # str | filter by partner (optional)
    offer_type = 'offer_type_example' # str | filter by offerType (optional)
    product_id = 'product_id_example' # str | filter by productId (optional)
    buyer_id = 'buyer_id_example' # str | filter by buyerId (optional)
    hubspot_deal_id = 'hubspot_deal_id_example' # str | filter by hubspot Deal ID (optional)
    salesforce_opportunity_id = 'salesforce_opportunity_id_example' # str | filter by salesforce Opportunity ID (optional)
    dynamics365_opportunity_id = 'dynamics365_opportunity_id_example' # str | filter by Microsoft Dynamics 365 Opportunity ID (lowercased GUID, no braces) (optional)
    contact_id = 'contact_id_example' # str | filter by contactId (optional)
    channel_type = 'channel_type_example' # str | filter by channelType (DIRECT, RESALE) (optional)
    pricing_type = 'pricing_type_example' # str | filter by pricingType (CONTRACT, CUD, FIXED_FEE, etc.) (optional)
    product_type = 'product_type_example' # str | filter by productType (AMI, SAAS, CONTAINER, etc.) (optional)
    limit = 56 # int | List pagination size, default 1000, max value is 1000 (optional)
    offset = 56 # int | List pagination offset, default 0 (optional)

    try:
        # list offers
        api_response = api_instance.list_offers(org_id, status=status, partner=partner, offer_type=offer_type, product_id=product_id, buyer_id=buyer_id, hubspot_deal_id=hubspot_deal_id, salesforce_opportunity_id=salesforce_opportunity_id, dynamics365_opportunity_id=dynamics365_opportunity_id, contact_id=contact_id, channel_type=channel_type, pricing_type=pricing_type, product_type=product_type, limit=limit, offset=offset)
        print("The response of OfferApi->list_offers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->list_offers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **status** | **str**| filter by offer status | [optional] 
 **partner** | **str**| filter by partner | [optional] 
 **offer_type** | **str**| filter by offerType | [optional] 
 **product_id** | **str**| filter by productId | [optional] 
 **buyer_id** | **str**| filter by buyerId | [optional] 
 **hubspot_deal_id** | **str**| filter by hubspot Deal ID | [optional] 
 **salesforce_opportunity_id** | **str**| filter by salesforce Opportunity ID | [optional] 
 **dynamics365_opportunity_id** | **str**| filter by Microsoft Dynamics 365 Opportunity ID (lowercased GUID, no braces) | [optional] 
 **contact_id** | **str**| filter by contactId | [optional] 
 **channel_type** | **str**| filter by channelType (DIRECT, RESALE) | [optional] 
 **pricing_type** | **str**| filter by pricingType (CONTRACT, CUD, FIXED_FEE, etc.) | [optional] 
 **product_type** | **str**| filter by productType (AMI, SAAS, CONTAINER, etc.) | [optional] 
 **limit** | **int**| List pagination size, default 1000, max value is 1000 | [optional] 
 **offset** | **int**| List pagination offset, default 0 | [optional] 

### Return type

[**List[WorkloadOffer]**](WorkloadOffer.md)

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
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **query_offers**
> CrudListBaseResponseOrmWorkloadOffer query_offers(org_id, page_size=page_size, page_number=page_number, fields=fields, q=q, s=s, search=search)

query offers

Query offers with filtering, sorting, and pagination using CRUD query language. Supports complex filters, sorting by multiple fields, and pagination.

### Example

* Api Key Authentication (APIKeyAuth):

```python
import suger_sdk_python
from suger_sdk_python.models.crud_list_base_response_orm_workload_offer import CrudListBaseResponseOrmWorkloadOffer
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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    page_size = 56 # int | Number of items per page (default 20, max 1000) (optional)
    page_number = 56 # int | Page number (default 1) (optional)
    fields = 'fields_example' # str | Comma-separated fields to return (e.g., 'id,name,status'). Dot notation supported for JSONB paths (e.g., 'info.awsResaleAuthorizationId'). (optional)
    q = 'q_example' # str | LISP-style filter expression (e.g., '(= status \\ (optional)
    s = 's_example' # str | Sort fields: 'field:asc,field2:desc' or '-field,field2' format (e.g., 'creation_time:desc,name:asc' or '-creation_time,name') (optional)
    search = 'search_example' # str | Free-text substring search (case-insensitive, max 256 chars) over name, buyer name, product name, external_id, product_id, buyer_id, partner, service, offer_type, status, sub_status, currency, commit amount, expiry date, CRM opportunity/deal IDs, billing accounts, and AWS/Azure/GCP account IDs. Comma-separated terms are AND-combined (max 8 terms; more returns 400). Combines with q filters and s sort. (optional)

    try:
        # query offers
        api_response = api_instance.query_offers(org_id, page_size=page_size, page_number=page_number, fields=fields, q=q, s=s, search=search)
        print("The response of OfferApi->query_offers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->query_offers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **page_size** | **int**| Number of items per page (default 20, max 1000) | [optional] 
 **page_number** | **int**| Page number (default 1) | [optional] 
 **fields** | **str**| Comma-separated fields to return (e.g., &#39;id,name,status&#39;). Dot notation supported for JSONB paths (e.g., &#39;info.awsResaleAuthorizationId&#39;). | [optional] 
 **q** | **str**| LISP-style filter expression (e.g., &#39;(&#x3D; status \\ | [optional] 
 **s** | **str**| Sort fields: &#39;field:asc,field2:desc&#39; or &#39;-field,field2&#39; format (e.g., &#39;creation_time:desc,name:asc&#39; or &#39;-creation_time,name&#39;) | [optional] 
 **search** | **str**| Free-text substring search (case-insensitive, max 256 chars) over name, buyer name, product name, external_id, product_id, buyer_id, partner, service, offer_type, status, sub_status, currency, commit amount, expiry date, CRM opportunity/deal IDs, billing accounts, and AWS/Azure/GCP account IDs. Comma-separated terms are AND-combined (max 8 terms; more returns 400). Combines with q filters and s sort. | [optional] 

### Return type

[**CrudListBaseResponseOrmWorkloadOffer**](CrudListBaseResponseOrmWorkloadOffer.md)

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated list of offers |  -  |
**400** | Bad request error |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_offer_notifications**
> str send_offer_notifications(org_id, offer_id, contact_ids=contact_ids)

notify offer contacts

Send offer notifications to the given contact ids. If contactIDs is empty, send notifications to all contacts of the offer.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    contact_ids = ['contact_ids_example'] # List[str] | List of Contact IDs, if emoty or nil, send notifications to all contacts of the offer (optional)

    try:
        # notify offer contacts
        api_response = api_instance.send_offer_notifications(org_id, offer_id, contact_ids=contact_ids)
        print("The response of OfferApi->send_offer_notifications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->send_offer_notifications: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
 **contact_ids** | [**List[str]**](str.md)| List of Contact IDs, if emoty or nil, send notifications to all contacts of the offer | [optional] 

### Return type

**str**

### Authorization

[APIKeyAuth](../README.md#APIKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | empty string if success |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **sync_offer**
> str sync_offer(org_id, offer_id)

Sync Offer

Sync the given offer from its partner. Such as AWS marketplace, Azure marketplace or GCP marketplace.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID

    try:
        # Sync Offer
        api_response = api_instance.sync_offer(org_id, offer_id)
        print("The response of OfferApi->sync_offer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->sync_offer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 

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
**200** | Empty string if sync is successfully triggered |  -  |
**400** | Bad request error |  -  |
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_offer_meta_info**
> WorkloadMetaInfo update_offer_meta_info(org_id, offer_id, data)

update offer meta info

Update the meta info of the given offer.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    data = suger_sdk_python.WorkloadMetaInfo() # WorkloadMetaInfo | Offer meta info to update

    try:
        # update offer meta info
        api_response = api_instance.update_offer_meta_info(org_id, offer_id, data)
        print("The response of OfferApi->update_offer_meta_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->update_offer_meta_info: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
 **data** | [**WorkloadMetaInfo**](WorkloadMetaInfo.md)| Offer meta info to update | 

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
**405** | Method not allowed |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_offer_price**
> UpdateProductPriceResponse update_offer_price(org_id, offer_id, data)

Update offer pricing (unified format)

Add new usage dimensions or update existing dimension rates (at negotiated rates) on a released AWS private offer. AWS validates whether modifying an existing dimension is permitted. A new dimension must already exist on the product's public offer.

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
    api_instance = suger_sdk_python.OfferApi(api_client)
    org_id = 'org_id_example' # str | Organization ID
    offer_id = 'offer_id_example' # str | Offer ID
    data = suger_sdk_python.UpdateProductPriceRequest() # UpdateProductPriceRequest | the unified pricing changes

    try:
        # Update offer pricing (unified format)
        api_response = api_instance.update_offer_price(org_id, offer_id, data)
        print("The response of OfferApi->update_offer_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OfferApi->update_offer_price: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **org_id** | **str**| Organization ID | 
 **offer_id** | **str**| Offer ID | 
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
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

