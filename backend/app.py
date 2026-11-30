
import os
from pathlib import Path

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename

from ingestion.loader import load_document
from ingestion.chunker import chunk_documents
from rag.vector_store import add_chunks_to_vector_store
from rag.generator import generate_answer
from rag.citations import build_citations


app = Flask(__name__)
CORS(app)

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"

ALLOWED_EXTENSIONS = {"pdf", "txt", "csv"}

UPLOAD_FOLDER.mkdir(exist_ok=True)

app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "RAG Document Chatbot API is running!",
        "status": "success"
    })


@app.route("/api/upload", methods=["POST"])
def upload_document():

    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if not file.filename:
        return jsonify({"error": "No file selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({
            "error": "Only PDF, TXT and CSV files are supported"
        }), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    file_path = UPLOAD_FOLDER / filename

    try:
        file.save(file_path)

        documents = load_document(str(file_path))

        chunks = chunk_documents(
            documents,
            chunk_size=500,
            chunk_overlap=100
        )

        if not chunks:
            file_path.unlink(missing_ok=True)
            return jsonify({
                "error": "The uploaded file contains no readable text"
            }), 400

        add_chunks_to_vector_store(chunks)

        return jsonify({
            "message": "Document uploaded and indexed successfully",
            "filename": filename,
            "documents_loaded": len(documents),
            "chunks_created": len(chunks)
        }), 201

    except Exception as error:
        file_path.unlink(missing_ok=True)
        app.logger.exception("Document upload failed")
        return jsonify({
            "error": "Document processing failed",
            "details": str(error)
        }), 500


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Question is required"}), 400

    try:
        result = generate_answer(question)

        citations = build_citations(result["sources"])

        return jsonify({
            "answer": result["answer"],
            "sources": citations
        }), 200

    except Exception as error:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "Failed to generate answer",
            "details": str(error)
        }), 500


@app.route("/api/documents", methods=["GET"])
def list_documents():

    try:
        documents = []

        if UPLOAD_FOLDER.exists():
            for file_path in UPLOAD_FOLDER.iterdir():
                if file_path.is_file():
                    documents.append({
                        "filename": file_path.name,
                        "file_type": file_path.suffix.lstrip(".").lower(),
                        "size_bytes": file_path.stat().st_size
                    })

        return jsonify({"documents": documents}), 200

    except Exception as error:
        app.logger.exception("Document listing failed")
        return jsonify({
            "error": "Could not list documents",
            "details": str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
