"""
本地翻译服务 - 使用 translators 库
支持多个翻译引擎:Google, Bing, Baidu 等
"""

class LocalTranslator:
    """本地翻译器 - 使用 translators 库"""
    
    @classmethod
    def translate(cls, text, source_lang="de", target_lang="zh", engine="bing"):
        """
        翻译文本
        
        Args:
            text: 要翻译的文本
            source_lang: 源语言代码 (默认 "de" 德语)
            target_lang: 目标语言代码 (默认 "zh" 中文)
            engine: 翻译引擎 ("bing", "google", "baidu" 等)
        
        Returns:
            翻译后的文本
        """
        if not text or not text.strip():
            return ""
        
        try:
            import translators as ts
            
            # 尝试主要引擎 (bing)
            try:
                result = ts.translate_text(
                    query_text=text,
                    translator=engine,
                    from_language=source_lang,
                    to_language=target_lang,
                    timeout=10
                )
                return result
            except Exception as e1:
                print(f"Primary engine {engine} failed: {e1}")
                # 备用引擎 1: google
                try:
                    result = ts.translate_text(
                        query_text=text,
                        translator="google",
                        from_language=source_lang,
                        to_language=target_lang,
                        timeout=10
                    )
                    return result
                except Exception as e2:
                    print(f"Backup engine google failed: {e2}")
                    # 备用引擎 2: alibaba (if available, or just returning error)
                    return f"Translation failed: {str(e1)} | {str(e2)}"
        except Exception as e:
            return f"Translation error: {str(e)}"
