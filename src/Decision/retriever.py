from pathlib import Path

def load_documents():
    #dictionary
    documents ={}
    folder = Path(__file__).resolve().parent.parent / "knowledge"

    for file in folder.glob("*.txt"):
        # Use the filename as the key and the file contents as the value.
        documents[file.name]= file.read_text( encoding = "utf-8")

    return documents

def retrieve(question):

    documents = load_documents()
    question = question.lower()

    for filename, content in documents.items():
        if question in content.lower():
            return filename,content

    return None, None
