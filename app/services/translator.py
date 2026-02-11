
from config import Config
import hashlib
import hmac
import json
import datetime
import requests

class Translator:
    SERVICE = "translate"
    HOST = "translate.volcengineapi.com"
    ENDPOINT = f"https://{HOST}"

    @staticmethod
    def sign(key, msg):
        return hmac.new(key, msg.encode('utf-8'), hashlib.sha256).digest()

    @staticmethod
    def get_signature_key(secret_key, date_stamp, region_name, service_name):
        k_date = Translator.sign(('AWS4' + secret_key).encode('utf-8'), date_stamp)
        k_region = Translator.sign(k_date, region_name)
        k_service = Translator.sign(k_region, service_name)
        k_signing = Translator.sign(k_service, 'aws4_request')
        return k_signing

    @classmethod
    def translate(cls, text, source_lang="de", target_lang="zh"):
        if not text or not text.strip():
            return ""

        action = "TranslateText"
        version = "2020-06-01"
        
        body = {
            "SourceLanguage": source_lang,
            "TargetLanguage": target_lang,
            "TextList": [text]
        }
        body_str = json.dumps(body)
        
        t = datetime.datetime.utcnow()
        amz_date = t.strftime('%Y%m%dT%H%M%SZ')
        date_stamp = t.strftime('%Y%m%d')
        
        headers = {
            'Content-Type': 'application/json',
            'Host': cls.HOST,
            'X-Date': amz_date,
        }
        
        method = 'POST'
        canonical_uri = '/'
        canonical_querystring = f'Action={action}&Version={version}'
        signed_headers = 'content-type;host;x-date'
        payload_hash = hashlib.sha256(body_str.encode('utf-8')).hexdigest()
        
        canonical_headers = f"content-type:{headers['Content-Type']}\nhost:{cls.HOST}\nx-date:{amz_date}\n"
        canonical_request = f"{method}\n{canonical_uri}\n{canonical_querystring}\n{canonical_headers}\n{signed_headers}\n{payload_hash}"
        
        algorithm = 'AWS4-HMAC-SHA256'
        credential_scope = f"{date_stamp}/{Config.VOLC_REGION}/{cls.SERVICE}/aws4_request"
        string_to_sign = f"{algorithm}\n{amz_date}\n{credential_scope}\n{hashlib.sha256(canonical_request.encode('utf-8')).hexdigest()}"
        
        signing_key = cls.get_signature_key(Config.VOLC_SECRET_KEY, date_stamp, Config.VOLC_REGION, cls.SERVICE)
        signature = hmac.new(signing_key, string_to_sign.encode('utf-8'), hashlib.sha256).hexdigest()
        
        authorization_header = f"{algorithm} Credential={Config.VOLC_ACCESS_KEY}/{credential_scope}, SignedHeaders={signed_headers}, Signature={signature}"
        headers['Authorization'] = authorization_header
        
        url = f"{cls.ENDPOINT}/?{canonical_querystring}"
        
        try:
            response = requests.post(url, headers=headers, data=body_str, timeout=30)
            
            if response.status_code != 200:
                try:
                    err = response.json()
                    if 'ResponseMetadata' in err and 'Error' in err['ResponseMetadata']:
                        return f"API错误: {err['ResponseMetadata']['Error'].get('Message')}"
                except:
                    pass
                return f"HTTP错误 {response.status_code}: {response.text[:200]}"
                
            result = response.json()
            
            if 'TranslationList' in result and len(result['TranslationList']) > 0:
                t_items = result['TranslationList']
                if t_items:
                    # Fix: Return the first translation
                    return t_items[0].get('Translation', '')
            
            return f"翻译失败: {result}"
        except Exception as e:
            return f"翻译异常: {str(e)}"
