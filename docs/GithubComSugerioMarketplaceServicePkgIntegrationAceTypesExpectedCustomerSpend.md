# GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **str** | Represents the estimated monthly revenue that the partner expects to earn from the opportunity. This helps in forecasting financial returns. Type: String Pattern: ^(0|([1-9][0-9]{0,30}))(\\.[0-9]{0,2})?$ Required: Yes | [optional] 
**currency_code** | **str** | Indicates the currency in which the revenue estimate is provided. This helps in understanding the financial impact across different markets. Type: String Pattern: ^USD$ Valid Values: USD | EUR | GBP | AUD | CAD | CNY | NZD | INR | JPY | CHF | SEK | AED | AFN | ALL | AMD | ANG | AOA | ARS | AWG | AZN | BAM | BBD | BDT | BGN | BHD | BIF | BMD | BND | BOB | BOV | BRL | BSD | BTN | BWP | BYN | BZD | CDF | CHE | CHW | CLF | CLP | COP | COU | CRC | CUC | CUP | CVE | CZK | DJF | DKK | DOP | DZD | EGP | ERN | ETB | FJD | FKP | GEL | GHS | GIP | GMD | GNF | GTQ | GYD | HKD | HNL | HRK | HTG | HUF | IDR | ILS | IQD | IRR | ISK | JMD | JOD | KES | KGS | KHR | KMF | KPW | KRW | KWD | KYD | KZT | LAK | LBP | LKR | LRD | LSL | LYD | MAD | MDL | MGA | MKD | MMK | MNT | MOP | MRU | MUR | MVR | MWK | MXN | MXV | MYR | MZN | NAD | NGN | NIO | NOK | NPR | OMR | PAB | PEN | PGK | PHP | PKR | PLN | PYG | QAR | RON | RSD | RUB | RWF | SAR | SBD | SCR | SDG | SGD | SHP | SLL | SOS | SRD | SSP | STN | SVC | SYP | SZL | THB | TJS | TMT | TND | TOP | TRY | TTD | TWD | TZS | UAH | UGX | USN | UYI | UYU | UZS | VEF | VND | VUV | WST | XAF | XCD | XDR | XOF | XPF | XSU | XUA | YER | ZAR | ZMW | ZWL Required: Yes | [optional] 
**estimation_url** | **str** | EstimationUrl A URL providing additional information or context about the spend estimation. Type: String Length Constraints: Minimum length of 4. Maximum length of 255. Required: No | [optional] 
**frequency** | **str** | Indicates how frequently the customer is expected to spend the projected amount. This can include values such as Monthly, Quarterly, or Annually. The default value is Monthly, representing recurring monthly spend. Type: String Valid Values: Monthly Required: Yes | [optional] 
**target_company** | **str** | Specifies the name of the partner company that is expected to generate revenue from the opportunity. This field helps track the partner’s involvement in the opportunity. Type: String Length Constraints: Minimum length of 0. Maximum length of 80. Required: Yes | [optional] 

## Example

```python
from suger_sdk_python.models.github_com_sugerio_marketplace_service_pkg_integration_ace_types_expected_customer_spend import GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend

# TODO update the JSON string below
json = "{}"
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend from a JSON string
github_com_sugerio_marketplace_service_pkg_integration_ace_types_expected_customer_spend_instance = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend.from_json(json)
# print the JSON string representation of the object
print(GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend.to_json())

# convert the object into a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_expected_customer_spend_dict = github_com_sugerio_marketplace_service_pkg_integration_ace_types_expected_customer_spend_instance.to_dict()
# create an instance of GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend from a dict
github_com_sugerio_marketplace_service_pkg_integration_ace_types_expected_customer_spend_from_dict = GithubComSugerioMarketplaceServicePkgIntegrationAceTypesExpectedCustomerSpend.from_dict(github_com_sugerio_marketplace_service_pkg_integration_ace_types_expected_customer_spend_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


