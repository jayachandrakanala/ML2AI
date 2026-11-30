from src.document_index import generate_document_index


def test_document_index_tracks_additions_updates_and_removals(tmp_path):
    """Refresh the generated index as supported source files change."""
    documents_dir = tmp_path / "documents"
    documents_dir.mkdir()
    guide = documents_dir / "workflow.md"
    guide.write_text("first version", encoding="utf-8")
    (documents_dir / "diagram.pdf").write_bytes(b"pdf placeholder")
    (documents_dir / "unsupported.docx").write_bytes(b"not indexed")

    index_path = generate_document_index(documents_dir)
    initial_index = index_path.read_text(encoding="utf-8")

    assert "workflow.md" in initial_index
    assert "diagram.pdf" in initial_index
    assert "unsupported.docx" not in initial_index
    assert "index.md" not in initial_index
    original_size = guide.stat().st_size

    guide.write_text("updated workflow documentation", encoding="utf-8")
    (documents_dir / "new_document.txt").write_text("new", encoding="utf-8")
    updated_index = generate_document_index(documents_dir).read_text(
        encoding="utf-8"
    )

    assert updated_index != initial_index
    assert "new_document.txt" in updated_index
    assert f"{guide.stat().st_size} bytes" in updated_index
    assert f"{original_size} bytes" not in updated_index

    guide.unlink()
    final_index = generate_document_index(documents_dir).read_text(
        encoding="utf-8"
    )

    assert "workflow.md" not in final_index
    assert "new_document.txt" in final_index


def test_vector_store_initialization_indexes_generated_index(tmp_path, monkeypatch):
    """Include the current generated inventory in the document vector store."""
    import src.graph_nodes as graph_nodes

    documents_dir = tmp_path / "documents"
    documents_dir.mkdir()
    (documents_dir / "notes.md").write_text(
        "Notes about the project.",
        encoding="utf-8",
    )
    indexed_documents = []

    class FakeEmbeddings:
        pass

    class FakeVectorStore:
        def __init__(self, **kwargs):
            pass

        def add_texts(self, texts, metadatas, ids):
            indexed_documents.extend(zip(texts, metadatas, ids))

        def get(self, where, include):
            return {"ids": []}

        def delete(self, ids):
            raise AssertionError(f"Unexpected stale-image deletion: {ids}")

    monkeypatch.setattr(
        "src.local_embeddings.LocalEmbeddingGemmaEmbeddings", FakeEmbeddings
    )
    monkeypatch.setattr(graph_nodes, "Chroma", FakeVectorStore)
    monkeypatch.setattr(graph_nodes, "DOCS_DIRECTORY", str(documents_dir))
    monkeypatch.setattr(
        graph_nodes, "IMAGE_STORE_DIRECTORY", str(tmp_path / "images")
    )
    monkeypatch.setattr(graph_nodes, "PERSIST_DIRECTORY", str(tmp_path / "chroma"))
    graph_nodes._cached_load_embeddings_and_vector_store.clear()
    try:
        graph_nodes._cached_load_embeddings_and_vector_store(True)
    finally:
        graph_nodes._cached_load_embeddings_and_vector_store.clear()

    assert any(
        metadata["source"] == "index.md"
        and "# Laddu Bullodu Document Index" in text
        for text, metadata, _ in indexed_documents
    )
