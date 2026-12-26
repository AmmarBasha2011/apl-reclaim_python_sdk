"""مولّد تلقائياً — مكتبة reclaim_python_sdk لـ APL.

مكتبة reclaim_python_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reclaim_python_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECLAIM_PYTHON_SDK_FUNCS = {
    "مكتبة_ريكليم_ترانسفورم_فور_ونتشين": "reclaim_python_sdk.reclaim.transform_for_onchain",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست": "reclaim_python_sdk.reclaim.ReclaimProofRequest",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_أضف_كونتيكست": "reclaim_python_sdk.reclaim.ReclaimProofRequest.add_context",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_إلى_جسون_نص": "reclaim_python_sdk.reclaim.ReclaimProofRequest.to_json_string",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_جلب_اب_رد_نداء_ورل": "reclaim_python_sdk.reclaim.ReclaimProofRequest.get_app_callback_url",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_جلب_ريكويست_ورل": "reclaim_python_sdk.reclaim.ReclaimProofRequest.get_request_url",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_جلب_ستاتوس_ورل": "reclaim_python_sdk.reclaim.ReclaimProofRequest.get_status_url",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_ضبط_اب_رد_نداء_ورل": "reclaim_python_sdk.reclaim.ReclaimProofRequest.set_app_callback_url",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_ضبط_بارامس": "reclaim_python_sdk.reclaim.ReclaimProofRequest.set_params",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_ضبط_ريديريكت_ورل": "reclaim_python_sdk.reclaim.ReclaimProofRequest.set_redirect_url",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_فروم_جسون_نص": "reclaim_python_sdk.reclaim.ReclaimProofRequest.from_json_string",
    "مكتبة_ريكليم_ريكليم_بروف_ريكويست_ينيت": "reclaim_python_sdk.reclaim.ReclaimProofRequest.init",
    "مكتبة_ريكليم_فيريفي_بروف": "reclaim_python_sdk.reclaim.verify_proof",
    "مكتبة_سمارت_كونتراكت_بيكون_يمبل": "reclaim_python_sdk.smart_contract.BeaconImpl",
    "مكتبة_سمارت_كونتراكت_بيكون_يمبل_أغلق": "reclaim_python_sdk.smart_contract.BeaconImpl.close",
    "مكتبة_سمارت_كونتراكت_بيكون_يمبل_جلب_حالة": "reclaim_python_sdk.smart_contract.BeaconImpl.get_state",
    "مكتبة_سمارت_كونتراكت_جلب_كونتراكت": "reclaim_python_sdk.smart_contract.get_contract",
    "مكتبة_سمارت_كونتراكت_فيتش_يبوتش_بيانات": "reclaim_python_sdk.smart_contract.fetch_epoch_data",
    "مكتبة_سمارت_كونتراكت_ماك_بيكون": "reclaim_python_sdk.smart_contract.make_beacon",
    "مكتبة_وتيلس_أنواع_أي_كليم_معلومات": "reclaim_python_sdk.utils.types.AnyClaimInfo",
    "مكتبة_وتيلس_أنواع_أي_كليم_معلومات_إلى_جسون": "reclaim_python_sdk.utils.types.AnyClaimInfo.to_json",
    "مكتبة_وتيلس_أنواع_أي_كليم_معلومات_فروم_جسون": "reclaim_python_sdk.utils.types.AnyClaimInfo.from_json",
    "مكتبة_وتيلس_أنواع_أي_كليم_معلومات_فروم_كليم_معلومات": "reclaim_python_sdk.utils.types.AnyClaimInfo.from_claim_info",
    "مكتبة_وتيلس_أنواع_أي_كليم_معلومات_فروم_يدينتيفير": "reclaim_python_sdk.utils.types.AnyClaimInfo.from_identifier",
    "مكتبة_وتيلس_أنواع_إنشاء_فيريفيكاتيون_ريكويست": "reclaim_python_sdk.utils.types.CreateVerificationRequest",
    "مكتبة_وتيلس_أنواع_بدء_سيسيون_بارامس": "reclaim_python_sdk.utils.types.StartSessionParams",
    "مكتبة_وتيلس_أنواع_بروف_ريكويست_خيارات": "reclaim_python_sdk.utils.types.ProofRequestOptions",
    "مكتبة_وتيلس_أنواع_بروف_ريكويست_خيارات_إلى_جسون": "reclaim_python_sdk.utils.types.ProofRequestOptions.to_json",
    "مكتبة_وتيلس_أنواع_بروف_ريكويست_خيارات_فروم_جسون": "reclaim_python_sdk.utils.types.ProofRequestOptions.from_json",
    "مكتبة_وتيلس_أنواع_تيمبلات_بيانات": "reclaim_python_sdk.utils.types.TemplateData",
    "مكتبة_وتيلس_أنواع_تيمبلات_بيانات_إلى_جسون": "reclaim_python_sdk.utils.types.TemplateData.to_json",
    "مكتبة_وتيلس_أنواع_تيمبلات_بيانات_فروم_جسون": "reclaim_python_sdk.utils.types.TemplateData.from_json",
    "مكتبة_وتيلس_أنواع_حدّث_سيسيون_ريسبونس": "reclaim_python_sdk.utils.types.UpdateSessionResponse",
    "مكتبة_وتيلس_أنواع_ستاتوس_ورل_ريسبونس": "reclaim_python_sdk.utils.types.StatusUrlResponse",
    "مكتبة_وتيلس_أنواع_ستاتوس_ورل_ريسبونس_فروم_جسون": "reclaim_python_sdk.utils.types.StatusUrlResponse.from_json",
    "مكتبة_وتيلس_أنواع_سيجنيد_كليم": "reclaim_python_sdk.utils.types.SignedClaim",
    "مكتبة_وتيلس_أنواع_سيجنيد_كليم_إلى_جسون": "reclaim_python_sdk.utils.types.SignedClaim.to_json",
    "مكتبة_وتيلس_أنواع_سيجنيد_كليم_فروم_جسون": "reclaim_python_sdk.utils.types.SignedClaim.from_json",
    "مكتبة_وتيلس_أنواع_سيسيون": "reclaim_python_sdk.utils.types.Session",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس": "reclaim_python_sdk.utils.types.SessionStatus",
    "مكتبة_وتيلس_أنواع_سيسيون_فروم_جسون": "reclaim_python_sdk.utils.types.Session.from_json",
    "مكتبة_وتيلس_أنواع_كليم_معلومات": "reclaim_python_sdk.utils.types.ClaimInfo",
    "مكتبة_وتيلس_أنواع_كليم_معلومات_إلى_جسون": "reclaim_python_sdk.utils.types.ClaimInfo.to_json",
    "مكتبة_وتيلس_أنواع_كليم_معلومات_فروم_جسون": "reclaim_python_sdk.utils.types.ClaimInfo.from_json",
    "مكتبة_وتيلس_أنواع_كومبليت_كليم_بيانات": "reclaim_python_sdk.utils.types.CompleteClaimData",
    "مكتبة_وتيلس_أنواع_كومبليت_كليم_بيانات_إلى_جسون": "reclaim_python_sdk.utils.types.CompleteClaimData.to_json",
    "مكتبة_وتيلس_أنواع_كومبليت_كليم_بيانات_فروم_جسون": "reclaim_python_sdk.utils.types.CompleteClaimData.from_json",
    "مكتبة_وتيلس_أنواع_ينيت_سيسيون_ريسبونس": "reclaim_python_sdk.utils.types.InitSessionResponse",
    "مكتبة_وتيلس_أنواع_ينيت_سيسيون_ريسبونس_فروم_جسون": "reclaim_python_sdk.utils.types.InitSessionResponse.from_json",
    "مكتبة_وتيلس_بروف_وتيلس_إنشاء_لينك_ويث_تيمبلات_بيانات": "reclaim_python_sdk.utils.proof_utils.create_link_with_template_data",
    "مكتبة_وتيلس_بروف_وتيلس_اسيرت_فاليد_سيجنيد_كليم": "reclaim_python_sdk.utils.proof_utils.assert_valid_signed_claim",
    "مكتبة_وتيلس_بروف_وتيلس_جلب_شورتينيد_ورل": "reclaim_python_sdk.utils.proof_utils.get_shortened_url",
    "مكتبة_وتيلس_بروف_وتيلس_جلب_ويتنيسيس_فور_كليم": "reclaim_python_sdk.utils.proof_utils.get_witnesses_for_claim",
    "مكتبة_وتيلس_بروف_وتيلس_ريكوفير_سيجنيرس_من_سيجنيد_كليم": "reclaim_python_sdk.utils.proof_utils.recover_signers_of_signed_claim",
    "مكتبة_وتيلس_سيسيون_وتيلس_حدّث_سيسيون": "reclaim_python_sdk.utils.session_utils.update_session",
    "مكتبة_وتيلس_سيسيون_وتيلس_ينيت_سيسيون": "reclaim_python_sdk.utils.session_utils.init_session",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_بارام_فاليداتيون": "reclaim_python_sdk.utils.validation_utils.ParamValidation",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_باراميتيرس": "reclaim_python_sdk.utils.validation_utils.validate_parameters",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_خيارات": "reclaim_python_sdk.utils.validation_utils.validate_options",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_ريكويستيد_بروف": "reclaim_python_sdk.utils.validation_utils.validate_requested_proof",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_سيجناتور": "reclaim_python_sdk.utils.validation_utils.validate_signature",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_فونكتيون_بارامس": "reclaim_python_sdk.utils.validation_utils.validate_function_params",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_كونتيكست": "reclaim_python_sdk.utils.validation_utils.validate_context",
    "مكتبة_وتيلس_فاليداتيون_وتيلس_فاليدات_ورل": "reclaim_python_sdk.utils.validation_utils.validate_url",
    "مكتبة_وتيلس_لوجير_سجل_ليفيل": "reclaim_python_sdk.utils.logger.LogLevel",
    "مكتبة_وتيلس_لوجير_لوجير": "reclaim_python_sdk.utils.logger.Logger",
    "مكتبة_وتيلس_لوجير_لوجير_تراك": "reclaim_python_sdk.utils.logger.Logger.trace",
    "مكتبة_وتيلس_لوجير_لوجير_خطأ": "reclaim_python_sdk.utils.logger.Logger.error",
    "مكتبة_وتيلس_لوجير_لوجير_ديبوج": "reclaim_python_sdk.utils.logger.Logger.debug",
    "مكتبة_وتيلس_لوجير_لوجير_ضبط_سجل_ليفيل": "reclaim_python_sdk.utils.logger.Logger.set_log_level",
    "مكتبة_وتيلس_لوجير_لوجير_فاتال": "reclaim_python_sdk.utils.logger.Logger.fatal",
    "مكتبة_وتيلس_لوجير_لوجير_معلومات": "reclaim_python_sdk.utils.logger.Logger.info",
    "مكتبة_وتيلس_لوجير_لوجير_وارن": "reclaim_python_sdk.utils.logger.Logger.warn",
    "مكتبة_وتيلس_يرورس_أضف_كونتيكست_خطأ": "reclaim_python_sdk.utils.errors.AddContextError",
    "مكتبة_وتيلس_يرورس_ابليكاتيون_خطأ": "reclaim_python_sdk.utils.errors.ApplicationError",
    "مكتبة_وتيلس_يرورس_باكيند_سيرفير_خطأ": "reclaim_python_sdk.utils.errors.BackendServerError",
    "مكتبة_وتيلس_يرورس_بروف_نوت_فيريفيد_خطأ": "reclaim_python_sdk.utils.errors.ProofNotVerifiedError",
    "مكتبة_وتيلس_يرورس_بروفيدير_فيليد_خطأ": "reclaim_python_sdk.utils.errors.ProviderFailedError",
    "مكتبة_وتيلس_يرورس_جلب_اب_رد_نداء_ورل_خطأ": "reclaim_python_sdk.utils.errors.GetAppCallbackUrlError",
    "مكتبة_وتيلس_يرورس_جلب_ريكويست_ورل_خطأ": "reclaim_python_sdk.utils.errors.GetRequestUrlError",
    "مكتبة_وتيلس_يرورس_جلب_ريكويستيد_بروف_خطأ": "reclaim_python_sdk.utils.errors.GetRequestedProofError",
    "مكتبة_وتيلس_يرورس_جلب_ستاتوس_ورل_خطأ": "reclaim_python_sdk.utils.errors.GetStatusUrlError",
    "مكتبة_وتيلس_يرورس_حدّث_سيسيون_خطأ": "reclaim_python_sdk.utils.errors.UpdateSessionError",
    "مكتبة_وتيلس_يرورس_ريكليم_خطأ": "reclaim_python_sdk.utils.errors.ReclaimError",
    "مكتبة_وتيلس_يرورس_سيجناتور_جينيراتينج_خطأ": "reclaim_python_sdk.utils.errors.SignatureGeneratingError",
    "مكتبة_وتيلس_يرورس_سيجناتور_نوت_فاوند_خطأ": "reclaim_python_sdk.utils.errors.SignatureNotFoundError",
    "مكتبة_وتيلس_يرورس_سيسيون_نوت_ستارتيد_خطأ": "reclaim_python_sdk.utils.errors.SessionNotStartedError",
    "مكتبة_وتيلس_يرورس_ضبط_اب_رد_نداء_ورل_خطأ": "reclaim_python_sdk.utils.errors.SetAppCallbackUrlError",
    "مكتبة_وتيلس_يرورس_ضبط_بارامس_خطأ": "reclaim_python_sdk.utils.errors.SetParamsError",
    "مكتبة_وتيلس_يرورس_ضبط_ريديريكت_ورل_خطأ": "reclaim_python_sdk.utils.errors.SetRedirectUrlError",
    "مكتبة_وتيلس_يرورس_ضبط_سيجناتور_خطأ": "reclaim_python_sdk.utils.errors.SetSignatureError",
    "مكتبة_وتيلس_يرورس_كونفيرت_إلى_جسون_نص_خطأ": "reclaim_python_sdk.utils.errors.ConvertToJsonStringError",
    "مكتبة_وتيلس_يرورس_مهلة_خطأ": "reclaim_python_sdk.utils.errors.TimeoutError",
    "مكتبة_وتيلس_يرورس_نو_بروفيدير_بارامس_خطأ": "reclaim_python_sdk.utils.errors.NoProviderParamsError",
    "مكتبة_وتيلس_يرورس_ينفاليد_بارام_خطأ": "reclaim_python_sdk.utils.errors.InvalidParamError",
    "مكتبة_وتيلس_يرورس_ينفاليد_سيجناتور_خطأ": "reclaim_python_sdk.utils.errors.InvalidSignatureError",
    "مكتبة_وتيلس_يرورس_ينيت_خطأ": "reclaim_python_sdk.utils.errors.InitError",
    "مكتبة_وتيلس_يرورس_ينيت_سيسيون_خطأ": "reclaim_python_sdk.utils.errors.InitSessionError",
    "مكتبة_وتيلس_ينتيرفاسيس_بروف": "reclaim_python_sdk.utils.interfaces.Proof",
    "مكتبة_وتيلس_ينتيرفاسيس_بروف_فروم_جسون": "reclaim_python_sdk.utils.interfaces.Proof.from_json",
    "مكتبة_وتيلس_ينتيرفاسيس_بروفيدير_كليم_بيانات": "reclaim_python_sdk.utils.interfaces.ProviderClaimData",
    "مكتبة_وتيلس_ينتيرفاسيس_بروفيدير_كليم_بيانات_فروم_جسون": "reclaim_python_sdk.utils.interfaces.ProviderClaimData.from_json",
    "مكتبة_وتيلس_ينتيرفاسيس_بيكون": "reclaim_python_sdk.utils.interfaces.Beacon",
    "مكتبة_وتيلس_ينتيرفاسيس_بيكون_أغلق": "reclaim_python_sdk.utils.interfaces.Beacon.close",
    "مكتبة_وتيلس_ينتيرفاسيس_بيكون_جلب_حالة": "reclaim_python_sdk.utils.interfaces.Beacon.get_state",
    "مكتبة_وتيلس_ينتيرفاسيس_بيكون_حالة": "reclaim_python_sdk.utils.interfaces.BeaconState",
    "مكتبة_وتيلس_ينتيرفاسيس_ريكويستيد_بروف": "reclaim_python_sdk.utils.interfaces.RequestedProof",
    "مكتبة_وتيلس_ينتيرفاسيس_ريكويستيد_بروف_إلى_جسون": "reclaim_python_sdk.utils.interfaces.RequestedProof.to_json",
    "مكتبة_وتيلس_ينتيرفاسيس_كونتيكست": "reclaim_python_sdk.utils.interfaces.Context",
    "مكتبة_وتيلس_ينتيرفاسيس_كونتيكست_إلى_جسون": "reclaim_python_sdk.utils.interfaces.Context.to_json",
    "مكتبة_وتيلس_ينتيرفاسيس_كونتيكست_فروم_جسون": "reclaim_python_sdk.utils.interfaces.Context.from_json",
    "مكتبة_وتيلس_ينتيرفاسيس_ويتنيس_بيانات": "reclaim_python_sdk.utils.interfaces.WitnessData",
    "مكتبة_ويتنيس_إنشاء_سيجن_بيانات_فور_كليم": "reclaim_python_sdk.witness.create_sign_data_for_claim",
    "مكتبة_ويتنيس_جلب_يدينتيفير_فروم_كليم_معلومات": "reclaim_python_sdk.witness.get_identifier_from_claim_info",
    "مكتبة_ويتنيس_فيتش_ويتنيس_قائمة_فور_كليم": "reclaim_python_sdk.witness.fetch_witness_list_for_claim",
}

RECLAIM_PYTHON_SDK_CONSTS = {
    "مكتبة_ريكليم_افتراضي_ريكليم_رد_نداء_URL": "reclaim_python_sdk.reclaim.DEFAULT_RECLAIM_CALLBACK_URL",
    "مكتبة_ريكليم_افتراضي_ريكليم_ستاتوس_URL": "reclaim_python_sdk.reclaim.DEFAULT_RECLAIM_STATUS_URL",
    "مكتبة_سمارت_كونتراكت_افتراضي_CHAIN_ID": "reclaim_python_sdk.smart_contract.DEFAULT_CHAIN_ID",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_PROOF_جينيراتيون_ستارتيد": "reclaim_python_sdk.utils.types.SessionStatus.PROOF_GENERATION_STARTED",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_PROOF_جينيراتيون_سوكسيس": "reclaim_python_sdk.utils.types.SessionStatus.PROOF_GENERATION_SUCCESS",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_PROOF_جينيراتيون_فيليد": "reclaim_python_sdk.utils.types.SessionStatus.PROOF_GENERATION_FAILED",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_PROOF_سوبميتيد": "reclaim_python_sdk.utils.types.SessionStatus.PROOF_SUBMITTED",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_PROOF_سوبميسيون_فيليد": "reclaim_python_sdk.utils.types.SessionStatus.PROOF_SUBMISSION_FAILED",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_PROOF_مانوال_فيريفيكاتيون_سوبميتيد": "reclaim_python_sdk.utils.types.SessionStatus.PROOF_MANUAL_VERIFICATION_SUBMITED",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_USER_INIT_فيريفيكاتيون": "reclaim_python_sdk.utils.types.SessionStatus.USER_INIT_VERIFICATION",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_USER_ستارتيد_فيريفيكاتيون": "reclaim_python_sdk.utils.types.SessionStatus.USER_STARTED_VERIFICATION",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_سيسيون_INIT": "reclaim_python_sdk.utils.types.SessionStatus.SESSION_INIT",
    "مكتبة_وتيلس_أنواع_سيسيون_ستاتوس_سيسيون_ستارتيد": "reclaim_python_sdk.utils.types.SessionStatus.SESSION_STARTED",
    "مكتبة_وتيلس_بروف_وتيلس_باكيند_BASE_URL": "reclaim_python_sdk.utils.proof_utils.BACKEND_BASE_URL",
    "مكتبة_وتيلس_بروف_وتيلس_ريكليم_SHARE_URL": "reclaim_python_sdk.utils.proof_utils.RECLAIM_SHARE_URL",
    "مكتبة_وتيلس_سيسيون_وتيلس_افتراضي_ريكليم_ستاتوس_URL": "reclaim_python_sdk.utils.session_utils.DEFAULT_RECLAIM_STATUS_URL",
    "مكتبة_وتيلس_سيسيون_وتيلس_باكيند_BASE_URL": "reclaim_python_sdk.utils.session_utils.BACKEND_BASE_URL",
    "مكتبة_وتيلس_كونستانتس_افتراضي_ريكليم_رد_نداء_URL": "reclaim_python_sdk.utils.constants.DEFAULT_RECLAIM_CALLBACK_URL",
    "مكتبة_وتيلس_كونستانتس_افتراضي_ريكليم_ستاتوس_URL": "reclaim_python_sdk.utils.constants.DEFAULT_RECLAIM_STATUS_URL",
    "مكتبة_وتيلس_كونستانتس_باكيند_BASE_URL": "reclaim_python_sdk.utils.constants.BACKEND_BASE_URL",
    "مكتبة_وتيلس_كونستانتس_ريكليم_SHARE_URL": "reclaim_python_sdk.utils.constants.RECLAIM_SHARE_URL",
}

IMPORT_MODULES = ['reclaim_python_sdk', 'reclaim_python_sdk.reclaim', 'reclaim_python_sdk.smart_contract', 'reclaim_python_sdk.utils.constants', 'reclaim_python_sdk.utils.errors', 'reclaim_python_sdk.utils.interfaces', 'reclaim_python_sdk.utils.logger', 'reclaim_python_sdk.utils.proof_utils', 'reclaim_python_sdk.utils.session_utils', 'reclaim_python_sdk.utils.types', 'reclaim_python_sdk.utils.validation_utils', 'reclaim_python_sdk.witness']
IMPORT_CHECK = r"(?<![\w.])(?:reclaim_python_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECLAIM_PYTHON_SDK_HELP = [
    "# reclaim_python_sdk - مكتبة reclaim_python_sdk للغة APL",
]

_RECLAIM_PYTHON_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reclaim_python_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECLAIM_PYTHON_SDK_CONSTS:
        return RECLAIM_PYTHON_SDK_CONSTS[word]
    if word in RECLAIM_PYTHON_SDK_FUNCS:
        return RECLAIM_PYTHON_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECLAIM_PYTHON_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECLAIM_PYTHON_SDK_TOKEN.sub(_reclaim_python_sdk_replace, text)
