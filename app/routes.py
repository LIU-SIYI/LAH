
from flask import Blueprint, render_template, request, jsonify
from app.services.search_engine import SearchEngine
from app.services.diff_engine import DiffEngine
from app.services.local_translator import LocalTranslator
from app.models.database import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    print("DEBUG: Accessing root route")
    return render_template('index.html')

@main.route('/search')
def search():
    query = request.args.get('q', '').strip()
    if not query:
        return render_template('index.html', error="请输入搜索内容")

    title, desc, ids = SearchEngine.search(query)
    
    # If single ID match, redirect to detail or show detail directly?
    # For simplicity, let's show list first. 
    # But if it's a specific ID search (1 result and query is digit), let's show detail?
    # Actually, let's keep it simple: Show list, clicking item goes to detail.
    # UNLESS it's a direct ID search.
    
    if len(ids) == 1 and query.isdigit() and len(query) == 8:
        return detail(ids[0])
        
    return render_template('results.html', query=query, title=title, desc=desc, ids=ids)

@main.route('/detail/<item_id>')

def detail(item_id):
    original_item = db.get_by_id(item_id)
    if not original_item:
        return render_template('results.html', error=f"ID {item_id} Not Found")

    # Deep copy to avoid modifying DB in memory when cleaning text
    import copy
    import re
    item = copy.deepcopy(original_item)

    # Helper to clean text: reduce >1 empty lines to 1 (max 2 newlines)
    def clean_text(text):
        if not text: return ""
        # Normalize line endings
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        # Replace 3+ newlines (or newlines with spaces in between) with 2 newlines
        return re.sub(r'\n[ \t]*\n([ \t]*\n)+', '\n\n', text)

    # Clean context for all versions
    versions = ['旧版', '更新版', '最新版']
    for v_name in versions:
        if item.get(v_name, {}).get('found'):
            item[v_name]['context'] = clean_text(item[v_name]['context'])

    # Prepare data for template
    # We need to analyze diffs between versions
    
    # Calculate diffs
    diffs = {}
    if item.get('旧版', {}).get('found') and item.get('更新版', {}).get('found'):
        diffs['old_v_updated'] = DiffEngine.analyze(
            item['旧版'].get('context', ''), 
            item['更新版'].get('context', '')
        )
        
    if item.get('更新版', {}).get('found') and item.get('最新版', {}).get('found'):
        diffs['updated_v_latest'] = DiffEngine.analyze(
            item['更新版'].get('context', ''), 
            item['最新版'].get('context', '')
        )

    # Cross version diff (Old -> Latest) if Updated is missing?
    # JS logic: if old & latest exist but updated missing
    if item.get('旧版', {}).get('found') and not item.get('更新版', {}).get('found') and item.get('最新版', {}).get('found'):
        diffs['old_v_latest'] = DiffEngine.analyze(
            item['旧版'].get('context', ''), 
            item['最新版'].get('context', '')
        )

    return render_template('detail.html', item=item, item_id=item_id, diffs=diffs)

@main.route('/api/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text')
    if not text:
        return jsonify({"success": False, "error": "No text provided"})
        
    # Use LocalTranslator
    translation = LocalTranslator.translate(text)
    return jsonify({"success": True, "translation": translation})
