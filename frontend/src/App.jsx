
import { useEffect, useRef, useState } from "react";
import {
  Bot,
  User,
  FileText,
  Upload,
  Send,
  Sparkles,
  Trash2,
  Plus,
  CheckCircle2,
  LoaderCircle,
  MessageSquare,
  Database,
  ShieldCheck,
  X
} from "lucide-react";

import "./App.css";

const API_URL = "http://127.0.0.1:5000";

function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content:
        "Welcome to DocuMind AI. Upload your documents and I'll help you find answers using their actual content.",
      sources: []
    }
  ]);

  const [documents, setDocuments] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  const fileInputRef = useRef(null);
  const messagesEndRef = useRef(null);

  // Load previously uploaded documents
  const loadDocuments = async () => {
    try {
      const response = await fetch(`${API_URL}/api/documents`);
      const data = await response.json();

      if (response.ok) {
        setDocuments(data.documents || []);
      }
    } catch {
      setError("Unable to connect to the backend.");
    }
  };

  useEffect(() => {
    loadDocuments();
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth"
    });
  }, [messages, loading]);

  // Upload a document
  const uploadDocument = async (event) => {
    const file = event.target.files?.[0];

    if (!file) return;

    const allowed = ["pdf", "txt", "csv"];
    const extension = file.name.split(".").pop().toLowerCase();

    if (!allowed.includes(extension)) {
      setError("Please upload a PDF, TXT or CSV file.");
      event.target.value = "";
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setUploading(true);
    setError("");

    try {
      const response = await fetch(`${API_URL}/api/upload`, {
        method: "POST",
        body: formData
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Document upload failed.");
      }

      await loadDocuments();

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: `${data.filename} has been uploaded and indexed successfully. ${data.chunks_created} searchable chunks were created.`,
          sources: []
        }
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setUploading(false);
      event.target.value = "";
    }
  };

  // Send a question to the RAG backend
  const sendMessage = async (customQuestion) => {
    const userQuestion = (customQuestion ?? question).trim();

    if (!userQuestion || loading) return;

    setError("");

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: userQuestion,
        sources: []
      }
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question: userQuestion
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Unable to generate an answer.");
      }

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || []
        }
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const clearChat = () => {
    setMessages([
      {
        role: "assistant",
        content: "Your conversation has been cleared. What would you like to explore?",
        sources: []
      }
    ]);
    setError("");
  };

  const suggestions = [
    "Summarize my documents",
    "What are the key topics?",
    "Find important information"
  ];

  return (
    <div className="app-shell">

      {/* SIDEBAR */}
      <aside className="sidebar">

        <div className="brand">
          <div className="brand-logo">
            <Sparkles size={23} />
          </div>

          <div>
            <h2>DocuMind<span> AI</span></h2>
            <p>Intelligent document assistant</p>
          </div>
        </div>

        <button className="new-chat-btn" onClick={clearChat}>
          <Plus size={18} />
          New conversation
        </button>

        <div className="sidebar-heading">
          <span>YOUR WORKSPACE</span>
          <span className="document-count">{documents.length}</span>
        </div>

        <div className="upload-panel">
          <div className="upload-icon">
            <Upload size={22} />
          </div>

          <h3>Add your documents</h3>
          <p>Upload files to start asking questions.</p>

          <button
            className="upload-btn"
            onClick={() => fileInputRef.current?.click()}
            disabled={uploading}
          >
            {uploading ? (
              <LoaderCircle size={17} className="spin" />
            ) : (
              <Upload size={17} />
            )}
            {uploading ? "Uploading..." : "Choose files"}
          </button>

          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf,.txt,.csv"
            onChange={uploadDocument}
            hidden
          />

          <span className="file-types">PDF · TXT · CSV</span>
        </div>

        <div className="documents-section">
          <div className="section-title">
            <span>UPLOADED FILES</span>
          </div>

          {documents.length === 0 ? (
            <div className="empty-documents">
              <FileText size={23} />
              <p>No documents yet</p>
            </div>
          ) : (
            <div className="document-list">
              {documents.map((doc) => (
                <div className="document-item" key={doc.filename}>
                  <div className="document-file-icon">
                    <FileText size={18} />
                  </div>

                  <div className="document-info">
                    <strong title={doc.filename}>
                      {doc.filename}
                    </strong>
                    <span>
                      {doc.file_type?.toUpperCase()} · Indexed
                    </span>
                  </div>

                  <CheckCircle2
                    size={16}
                    className="document-check"
                  />
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="sidebar-bottom">
          <div className="connection-card">
            <div className="connection-indicator">
              <span />
              Local AI workspace
            </div>

            <p>
              <ShieldCheck size={14} />
              Your documents stay on your machine.
            </p>
          </div>

          <div className="profile">
            <div className="profile-avatar">DM</div>
            <div>
              <strong>DocuMind Workspace</strong>
              <span>Personal workspace</span>
            </div>
          </div>
        </div>
      </aside>

      {/* MAIN CONTENT */}
      <main className="main-content">

        <header className="topbar">
          <div className="page-heading">
            <div className="mobile-brand">
              <Sparkles size={20} />
              DocuMind AI
            </div>
            <h1>Document Assistant</h1>
            <p>Explore your knowledge with local AI.</p>
          </div>

          <div className="topbar-actions">
            <div className="engine-status">
              <span />
              Ollama connected
            </div>

            <button className="clear-btn" onClick={clearChat}>
              <Trash2 size={16} />
              Clear chat
            </button>
          </div>
        </header>

        {/* CHAT AREA */}
        <section className="chat-area">

          {messages.length === 1 && (
            <div className="welcome-section">
              <div className="welcome-badge">
                <Sparkles size={14} />
                YOUR PRIVATE AI KNOWLEDGE ASSISTANT
              </div>

              <div className="welcome-icon">
                <Bot size={34} />
              </div>

              <h2>
                Your documents.
                <br />
                <span>Your answers.</span>
              </h2>

              <p>
                Upload your files and discover information through
                intelligent, context-based conversations.
              </p>

              <div className="suggestion-list">
                {suggestions.map((suggestion) => (
                  <button
                    key={suggestion}
                    onClick={() => sendMessage(suggestion)}
                    disabled={loading}
                  >
                    <MessageSquare size={15} />
                    {suggestion}
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="message-list">
            {messages.map((message, index) => (
              <div
                className={`message-row ${message.role}`}
                key={index}
              >
                <div className={`message-avatar ${message.role}`}>
                  {message.role === "assistant" ? (
                    <Bot size={19} />
                  ) : (
                    <User size={19} />
                  )}
                </div>

                <div className="message-body">
                  <div className="message-meta">
                    <strong>
                      {message.role === "assistant"
                        ? "DocuMind AI"
                        : "You"}
                    </strong>

                    {message.role === "assistant" && (
                      <span className="ai-label">AI RESPONSE</span>
                    )}
                  </div>

                  <div className="message-text">
                    {message.content}
                  </div>

                  {message.sources?.length > 0 && (
                    <div className="source-section">
                      <div className="source-heading">
                        <Database size={16} />
                        Retrieved source references
                        <span>{message.sources.length}</span>
                      </div>

                      <div className="source-list">
                        {message.sources.map((source, sourceIndex) => (
                          <div
                            className="source-card"
                            key={`${source.chunk_id}-${sourceIndex}`}
                          >
                            <div className="source-card-top">
                              <div className="source-file-icon">
                                <FileText size={17} />
                              </div>

                              <div className="source-file-name">
                                <strong>{source.filename}</strong>
                                <span>
                                  {source.file_type?.toUpperCase()}
                                  {source.page_number != null &&
                                    ` · Page ${source.page_number}`}
                                  {source.row_number != null &&
                                    ` · Row ${source.row_number}`}
                                </span>
                              </div>
                            </div>

                            <p className="source-quote">
                              {source.quoted_text || source.text}
                            </p>

                            <div className="chunk-reference">
                              Chunk ID: {source.chunk_id}
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="message-row assistant">
                <div className="message-avatar assistant">
                  <Bot size={19} />
                </div>

                <div className="message-body">
                  <div className="message-meta">
                    <strong>DocuMind AI</strong>
                    <span className="ai-label">GENERATING</span>
                  </div>

                  <div className="thinking">
                    <LoaderCircle size={17} className="spin" />
                    Searching documents and preparing your answer...
                  </div>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>
        </section>

        {/* ERROR MESSAGE */}
        {error && (
          <div className="error-banner">
            <span>{error}</span>
            <button onClick={() => setError("")}>
              <X size={16} />
            </button>
          </div>
        )}

        {/* INPUT AREA */}
        <footer className="chat-footer">
          <div className="chat-input-box">
            <input
              type="text"
              placeholder="Ask a question about your documents..."
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter") sendMessage();
              }}
              disabled={loading}
            />

            <button
              className="send-btn"
              onClick={() => sendMessage()}
              disabled={!question.trim() || loading}
              aria-label="Send message"
            >
              <Send size={18} />
            </button>
          </div>

          <div className="footer-note">
            <span><ShieldCheck size={13} /> Local processing</span>
            <span>Powered by Ollama · ChromaDB · Flask</span>
          </div>
        </footer>
      </main>
    </div>
  );
}

export default App;


