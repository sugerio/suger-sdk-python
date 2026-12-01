# SugerRevenueShareTerms


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**clawback_window_days** | **int** | ClawbackWindowDays is the agreed grace period (in days) after the commission is paid during which the commission can be reversed if the deal churns. Zero/unset means \&quot;no clawback applies\&quot; — the Clawed Back state is unavailable on the lifecycle. When set (&gt;0), the detail UI computes Clawback Expiry Date &#x3D; PaymentDate + ClawbackWindowDays. | [optional] 
**commission_plan_id** | **str** | CommissionPlanID and CommissionPlanVersion name the commission plan, and its version, that applied to this partner and commission type when the terms were first set. The server writes them; a value a client sends is ignored. Both are empty when the terms came from the Standard Defaults. Later plan changes never alter them. | [optional] 
**commission_plan_version** | **int** |  | [optional] 
**commission_type** | **str** | Referral Fee, Reseller Margin, Cosell Split, Finder Fee | [optional] 
**from_standard_defaults** | **bool** | FromStandardDefaults says the terms were picked by hand from the Standard Defaults (\&quot;Use Standard Defaults\&quot;) when they were first set: no commission plan is recorded for them. A client may set it on the terms a copy first gets; the server keeps the stored value on every later write. | [optional] 
**max_cap** | **float** | MaxCap is the per-deal commission ceiling, snapshotted from the matching CommissionSetting at terms-agreed time. Pointer so nil (\&quot;no cap\&quot;) distinguishes from an explicit cap of 0. ComputeCommissionValue clamps the computed commission to this value when set. | [optional] 
**min_deal_value** | **float** | MinDealValue is the per-deal threshold below which no commission is earned, snapshotted from the matching CommissionSetting at terms-agreed time. Pointer so nil (\&quot;no floor\&quot;) distinguishes from an explicit 0. ComputeCommissionValue returns a $0 commission when DealValueAmount is below this floor; the lifecycle still runs so the audit trail records the closed-Won transition. | [optional] 
**payment_trigger** | **str** | On Close, On Invoice, On Payment, Custom, Not Applicable | [optional] 
**revenue_share_model** | [**StructsSugerRevenueShareModel**](StructsSugerRevenueShareModel.md) |  | [optional] 
**revenue_share_notes** | **str** |  | [optional] 
**share_amount** | **float** | flat fee, used when model is \&quot;Fixed Amount\&quot; | [optional] 
**share_currency** | **str** | ISO 4217, paired with ShareAmount | [optional] 
**share_percentage** | **float** | SharePercentage and ShareAmount drop &#x60;omitempty&#x60; deliberately: 0 is a legitimate persisted value (parties may agree on \&quot;no commission for this deal\&quot;, see the &gt;&#x3D; 0 branches in create_referral_validator.go and update_referral_validator.go). With &#x60;omitempty&#x60; Go&#39;s JSON encoder strips zero values and the frontend can&#39;t tell apart \&quot;saved as 0\&quot; from \&quot;never set\&quot; — the Partner Cut renders as \&quot;--\&quot; instead of $0.00. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_revenue_share_terms import SugerRevenueShareTerms

# TODO update the JSON string below
json = "{}"
# create an instance of SugerRevenueShareTerms from a JSON string
suger_revenue_share_terms_instance = SugerRevenueShareTerms.from_json(json)
# print the JSON string representation of the object
print(SugerRevenueShareTerms.to_json())

# convert the object into a dict
suger_revenue_share_terms_dict = suger_revenue_share_terms_instance.to_dict()
# create an instance of SugerRevenueShareTerms from a dict
suger_revenue_share_terms_from_dict = SugerRevenueShareTerms.from_dict(suger_revenue_share_terms_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


