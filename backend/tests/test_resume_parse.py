from app.services.docai_client import parse_resume_local
import os
import tempfile

def test_parse_resume_local():
    content = "John Doe\nEmail: john@example.com\nSkills: Python, SQL, Excel\n"
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".txt")
    with open(tmp.name, "w", encoding="utf-8") as f:
        f.write(content)
    res = parse_resume_local(tmp.name)
    assert res is not None
    assert "python" in [s.lower() for s in res.skills]
    os.remove(tmp.name)
