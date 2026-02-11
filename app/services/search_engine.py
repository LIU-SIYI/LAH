
from app.models.database import db

class SearchEngine:
    @staticmethod
    def search(query):
        """
        Main search entry point.
        Returns: (title, description, [id_list])
        """
        query = query.strip()
        if not query:
            return "错误", "请输入搜索内容", []

        # 1. ID Search
        if query.isdigit() and len(query) == 8:
            item = db.get_by_id(query)
            if item:
                return f"ID: {query}", "精准匹配", [query]
            else:
                return f"ID: {query}", "未找到该ID", []

        # 2. Smart Instructions
        if '新增' in query or ('最新版' in query and '新' in query):
            ids = SearchEngine.find_new()
            return "最新版新增的条目", f"共 {len(ids)} 个新增条目", ids
        
        elif '删除' in query or '移除' in query:
            ids = SearchEngine.find_deleted()
            return "最新版删除的条目", f"共 {len(ids)} 个删除条目", ids
            
        elif '评估' in query or '待评' in query or 'zu bewerten' in query:
            ids = SearchEngine.find_by_kw('zu bewerten')
            return "待评估的条目", f"共 {len(ids)} 个待评估条目", ids
            
        elif '阻燃' in query or 'flame' in query.lower() or 'fire' in query.lower():
            ids = SearchEngine.find_by_kw('flame', 'fire', 'Flammschutz', 'Brandschutz', 'entflamm')
            return "阻燃性相关条目", f"共 {len(ids)} 个相关条目", ids
            
        elif '温度' in query or 'temperature' in query.lower():
            ids = SearchEngine.find_by_kw('temperature', 'Temperatur', '°C')
            return "温度相关条目", f"共 {len(ids)} 个相关条目", ids
            
        elif '禁止' in query or 'prohibited' in query.lower():
            ids = SearchEngine.find_by_kw('prohibited', 'untersagt', 'verboten')
            return "禁止性要求条目", f"共 {len(ids)} 个相关条目", ids
            
        elif '非功能性需求' in query:
            ids = SearchEngine.find_by_type('Nicht-funktionale')
            return "非功能性需求条目", f"共 {len(ids)} 个条目", ids
            
        elif '功能性需求' in query:
            ids = SearchEngine.find_by_type('Funktionale Anforderung')
            return "功能性需求条目", f"共 {len(ids)} 个条目", ids
            
        # 3. General Keyword Search
        else:
            ids = SearchEngine.find_by_kw(query)
            return f"关键词检索: {query}", f"共 {len(ids)} 个相关条目", ids

    @staticmethod
    def find_new():
        ids = []
        for item_id, data in db._data.items():
            latest = data.get('最新版', {})
            updated = data.get('更新版', {})
            old = data.get('旧版', {})
            
            if latest.get('found') and not updated.get('found') and not old.get('found'):
                ids.append(item_id)
        return sorted(ids)

    @staticmethod
    def find_deleted():
        ids = []
        for item_id, data in db._data.items():
            latest = data.get('最新版', {})
            updated = data.get('更新版', {})
            
            if not latest.get('found') and updated.get('found'):
                ids.append(item_id)
        return sorted(ids)

    @staticmethod
    def find_by_kw(*keywords):
        ids = []
        keywords = [k.lower() for k in keywords]
        for item_id, data in db._data.items():
            # Search in latest version only context
            latest = data.get('最新版', {})
            context = (latest.get('context') or '').lower()
            
            # OR logic: match any keyword
            if any(k in context for k in keywords):
                ids.append(item_id)
        
        return sorted(ids)[:200] # Limit to 200

    @staticmethod
    def find_by_type(type_str):
        ids = []
        for item_id, data in db._data.items():
            latest = data.get('最新版', {})
            t = latest.get('type') or ''
            if type_str in t:
                ids.append(item_id)
        return sorted(ids)[:200]
