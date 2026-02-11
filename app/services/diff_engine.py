
import difflib
import re

class DiffEngine:
    @staticmethod
    def split_sentences(text):
        if not text:
            return []
        # Split by newlines, trim, filter empty
        return [s.strip() for s in re.split(r'[\n]+', text) if s.strip()]

    @staticmethod
    def analyze(old_text, new_text):
        """
        Compare two texts at sentence level.
        Returns dict with added, removed, changed.
        """
        old_sentences = DiffEngine.split_sentences(old_text)
        new_sentences = DiffEngine.split_sentences(new_text)

        matcher = difflib.SequenceMatcher(None, old_sentences, new_sentences)
        
        result = {
            "added": [],
            "removed": [],
            "changed": []
        }

        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == 'replace':
                # Iterate through the replaced block
                # This is a bit detailed, simplistic approach:
                # If counts match, assume one-to-one change
                # If not, treat as remove + add
                olds = old_sentences[i1:i2]
                news = new_sentences[j1:j2]
                
                # Turn replacements into "changed" if they look similar enough
                # For now, let's just dump them as removed + added to be safe, 
                # unless it's a 1-to-1 replacement which is likely a modification
                if len(olds) == len(news):
                    for o, n in zip(olds, news):
                        result["changed"].append({"old": o, "new": n})
                else:
                    result["removed"].extend(olds)
                    result["added"].extend(news)
                    
            elif tag == 'delete':
                result["removed"].extend(old_sentences[i1:i2])
            elif tag == 'insert':
                result["added"].extend(new_sentences[j1:j2])
            elif tag == 'equal':
                pass # Ignore unchanged

        return result
