from flask import Flask, request, jsonify
from rag_chain import RagQAService

app = Flask(__name__)

@app.route("/rag", methods=["POST"])
def rag_endpoint():
    data = request.get_json(force=True)
    question = data.get("question", "")
    if not question:
        return jsonify({"error": "Missing question"}), 400
    try:
        qa = RagQAService.get_chain()
        result = qa({"query": question})
        return jsonify({"result": result["result"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)