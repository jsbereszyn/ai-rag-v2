import yaml
from langchain.docstore.document import Document

class DocumentLoader:
    _docs = None

    @classmethod
    def get_docs(cls, file_path="data.yaml"):
        if cls._docs is None:
            with open(file_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            # 支持 yaml 格式，每个文档为 dict
            docs_list = data.get("documents", [])
            result = []
            for doc in docs_list:
                # 如果是字符串，直接用；如果是 dict，序列化为文本
                if isinstance(doc, str):
                    result.append(Document(page_content=doc))
                elif isinstance(doc, dict):
                    # 可自定义格式化方式，这里简单用 yaml dump 转字符串
                    result.append(Document(page_content=yaml.dump(doc, allow_unicode=True)))
            cls._docs = result
        return cls._docs